[CmdletBinding()]
param([switch]$Install,[string]$Project,[switch]$Open,[switch]$NoEditor,[switch]$Zotero,[string]$Collection='//XDUTS',
      [ValidateSet('undergraduate','professional-master','academic-master','academic-doctor','professional-doctor')]
      [string]$Degree='professional-master',
      [ValidateSet('basic','full')][string]$Mode='basic',[switch]$NoBrowser)
$ErrorActionPreference='Stop'
if ($Mode -eq 'full' -and !$Project) { throw 'Full mode needs -Project. For existing projects run scripts/research.py.' }
if ($NoBrowser -and $Mode -ne 'full') { throw 'Use -NoBrowser with -Mode full.' }
if ($PSBoundParameters.ContainsKey('Degree') -and !$Project) { throw 'Use -Degree with -Project.' }
if ($Zotero -and !$Project) { throw 'Use -Zotero with -Project. For existing projects run scripts/zotero.py.' }
if ($Open -and (!$Project -or $NoEditor)) { throw 'Use -Open with -Project and an editor.' }
if ($Project -and (Test-Path -LiteralPath $Project)) { throw 'Choose a new project path. Existing folders are protected.' }
$source=Join-Path $PSScriptRoot '../assets/template'
function Has-App($name) { return [bool](Get-Command $name -CommandType Application -ErrorAction SilentlyContinue) }
function Refresh-Tools {
    $extra=@("$env:LOCALAPPDATA\Programs\Microsoft VS Code\bin","$env:ProgramFiles\Microsoft VS Code\bin")
    foreach($disk in Get-PSDrive -PSProvider FileSystem) {
        $extra+=@(Get-Item "$($disk.Root)texlive\20??\bin\windows" -ErrorAction SilentlyContinue | Sort-Object FullName -Descending | Select-Object -ExpandProperty FullName)
    }
    foreach($dir in $extra){ if(Test-Path -LiteralPath $dir){$env:Path+=";$dir"} }
    $env:Path+=';'+[Environment]::GetEnvironmentVariable('Path','Machine')+';'+[Environment]::GetEnvironmentVariable('Path','User')
}
function Install-TeX {
    $dir=Join-Path ([IO.Path]::GetTempPath()) ("xduts-"+[guid]::NewGuid())
    New-Item -ItemType Directory -Path $dir | Out-Null
    $url='https://mirrors.ctan.org/systems/texlive/tlnet/install-tl.zip'
    Write-Host "Downloading TeX Live installer to $dir. Full installation may take hours."
    Invoke-WebRequest -UseBasicParsing -Uri $url -OutFile "$dir/tl.zip"
    Invoke-WebRequest -UseBasicParsing -Uri "$url.sha512" -OutFile "$dir/check.txt"
    $sum=((Get-Content "$dir/check.txt" -Raw).Trim() -split '\s+')[0]
    if ($sum -ne (Get-FileHash "$dir/tl.zip" -Algorithm SHA512).Hash) { throw 'Installer checksum mismatch. No installer executed.' }
    Expand-Archive -LiteralPath "$dir/tl.zip" -DestinationPath "$dir/installer"
    $bat=@(Get-ChildItem "$dir/installer" -Recurse -File -Filter install-tl-windows.bat)
    if($bat.Count -ne 1){throw 'Unexpected TeX installer layout.'}
    Push-Location $bat[0].DirectoryName
    try {
        & $bat[0].FullName --no-interaction --scheme=scheme-full
        if($LASTEXITCODE){throw 'TeX Live installation failed.'}
    } finally {Pop-Location}
}
function Install-Fandol {
    $tree=(& kpsewhich -var-value=TEXMFHOME)
    if(!$tree -or ![IO.Path]::IsPathRooted($tree) -or $tree.Contains(';')){throw 'Check TEXMFHOME before adding Fandol.'}
    $dest=Join-Path $tree 'fonts/opentype/xduts-fandol'
    $tmp=Join-Path ([IO.Path]::GetTempPath()) ("xduts-font-"+[guid]::NewGuid())
    New-Item -ItemType Directory -Path $tmp | Out-Null
    Write-Host "Adding missing Fandol fonts to $dest"
    Invoke-WebRequest -UseBasicParsing -Uri 'https://mirrors.ctan.org/obsolete/fonts/fandol.zip' -OutFile "$tmp/fandol.zip"
    if((Get-FileHash "$tmp/fandol.zip" -Algorithm SHA256).Hash -ne '9dedbe62c740eb9c8234c601ab9537907d81044a7942bbfb1626b089bec83839'){throw 'Fandol checksum mismatch.'}
    Expand-Archive -LiteralPath "$tmp/fandol.zip" -DestinationPath $tmp
    [void][IO.Directory]::CreateDirectory($dest)
    foreach($font in Get-ChildItem -LiteralPath "$tmp/fandol" -Filter '*.otf'){
        if(!(& kpsewhich $font.Name)){[IO.File]::Copy($font.FullName,(Join-Path $dest $font.Name),$false)}
    }
}
$thesisClass = if ($Degree -eq 'undergraduate') { 'xduugthesis.cls' } else { 'xdupgthesis.cls' }
function Missing-TeX {
    foreach($name in 'xelatex','latexmk','bibtex','kpsewhich'){
        if(!(Has-App $name)){ $name }
    }
    if(Has-App 'kpsewhich'){
        foreach($file in $thesisClass,'xdufont.sty','gbt7714.sty','gbt7714-numerical.bst','FandolSong-Regular.otf','texgyretermes-regular.otf'){
            if(!(& kpsewhich $file)){ $file }
        }
    }
}
Refresh-Tools
Push-Location $PSScriptRoot
try {
    $missing=@(Missing-TeX)
    if($Install -and $missing.Count){
        if($missing.Count -eq 1 -and $missing[0] -eq 'FandolSong-Regular.otf'){
            Write-Host "Only Fandol is missing."
        } elseif(!(Has-App 'kpsewhich') -and !(Has-App 'xelatex') -and !(Has-App 'tlmgr') -and !(Has-App 'miktex')){
            Install-TeX
            Refresh-Tools
        } elseif(Has-App 'tlmgr'){
            & tlmgr install xetex latexmk bibtex xduts gbt7714 tex-gyre ctex
            if($LASTEXITCODE){throw 'Check TeX Live release and repository compatibility.'}
        } else {throw 'Repair the existing TeX distribution with its own package manager.'}
        if((Has-App 'kpsewhich') -and !(& kpsewhich FandolSong-Regular.otf)){Install-Fandol}
        $missing=@(Missing-TeX)
    }
    if(!$NoEditor){
        if(!(Has-App 'code') -and $Install){
            if(!(Has-App 'winget')){throw 'Install Windows App Installer (winget) or VS Code first.'}
            & winget install --id Microsoft.VisualStudioCode --exact --source winget --scope user
            if($LASTEXITCODE){throw 'VS Code installation failed.'}
            Refresh-Tools
        }
        if(Has-App 'code'){
            $ext=@(& code --list-extensions)
            if($LASTEXITCODE){throw 'Cannot inspect VS Code extensions.'}
            if($Install -and $ext -notcontains 'james-yu.latex-workshop'){
                & code --install-extension james-yu.latex-workshop
                if($LASTEXITCODE){throw 'Extension installation failed.'}
                $ext=@(& code --list-extensions)
            }
            if($ext -notcontains 'james-yu.latex-workshop'){$missing+='LaTeX Workshop'}
        } else {$missing+='VS Code CLI'}
    }
    if($missing.Count){throw "Missing: $($missing -join ', '). Use -Install or repair PATH and retry."}
    Write-Host 'Dependency checks passed.'
} finally {Pop-Location}
if($Project){
    New-Item -ItemType Directory -Path $Project | Out-Null
    Get-ChildItem -Force -LiteralPath $source | Copy-Item -Recurse -Destination $Project
    Push-Location -LiteralPath $Project
    try {
        if($Degree -eq 'undergraduate'){
            $ug=Join-Path $PSScriptRoot '../assets/undergraduate'
            Copy-Item -LiteralPath (Join-Path $ug 'main.tex') -Destination . -Force
            Get-ChildItem -LiteralPath (Join-Path $ug 'config') -File | Copy-Item -Destination ./config -Force
        } else {
            Set-Content -LiteralPath 'config/degree.tex' -Encoding ascii -Value ("\input{config/degrees/" + $Degree.ToLowerInvariant() + "}")
        }
        & latexmk -xelatex -synctex=1 -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build main.tex
        if($LASTEXITCODE -or !(Test-Path build/main.pdf) -or (Get-Item build/main.pdf).Length -lt 5){throw 'Build failed. Check build/main.log.'}
        if(Select-String -Path build/main.log -Pattern 'undefined (references|citations)|multiply defined|Missing character:'){throw 'Check references and fonts in build/main.log.'}
        Write-Host "Built $((Resolve-Path build/main.pdf).Path)"
        if($Mode -eq 'full'){
            $options=@((Join-Path $PSScriptRoot 'research.py'),$PWD.Path,'--collection',$Collection)
            if($Install){$options+='--install'}
            if($NoBrowser){$options+='--no-browser'}
            if(Has-App 'py'){ & py -3 @options }
            elseif(Has-App 'python'){ & python @options }
            else {throw 'Python 3.9+ required. Run scripts/research.py on this existing project after installing Python.'}
            $researchExit=$LASTEXITCODE
        } elseif($Zotero){
            $options=@((Join-Path $PSScriptRoot 'zotero.py'),$PWD.Path,'--collection',$Collection,'--wait','10')
            if($Install){$options+='--install'}
            if(Has-App 'py'){ & py -3 @options }
            elseif(Has-App 'python'){ & python @options }
            else {throw 'Python 3.9+ required for Zotero. Retry scripts/zotero.py on this existing project.'}
            if($LASTEXITCODE){throw 'Zotero setup incomplete. Retry scripts/zotero.py on this existing project.'}
        }
        if($Open){ & code --new-window . main.tex; if($LASTEXITCODE){throw 'VS Code launch failed.'} }
        if($Mode -eq 'full' -and $researchExit){throw 'Research setup incomplete. Keep the project and retry missing steps per README.'}
    } finally {Pop-Location}
}

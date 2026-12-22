@echo off
setlocal
where code >nul 2>&1
if errorlevel 1 (
  echo VS Code CLI not found. Add code to PATH and reopen the terminal.
  pause
  exit /b 1
)
if not exist "%~dp0main.tex" (
  echo Keep this launcher next to main.tex.
  pause
  exit /b 1
)
call code --list-extensions | findstr /i /x /l "james-yu.latex-workshop" >nul
if errorlevel 1 (
  echo Installing LaTeX Workshop...
  call code --install-extension james-yu.latex-workshop
  if errorlevel 1 (
    echo Extension installation failed. Check network or install in VS Code.
    pause
    exit /b 1
  )
)
call code --new-window "%~dp0." "%~dp0main.tex"
exit /b %errorlevel%

# 命令行与手动搭建

[返回首页](../README.md) · [提示词大全](prompts.md) · [常见问题](troubleshooting.md)

下文命令默认从含有 SKILL.md 的仓库根目录运行。进入论文工程后，按所在小节说明操作。版本检测和完整科研版需要 Python 3.9+。

## 版本检查

在含 `SKILL.md` 的仓库根目录执行，按实际环境使用 `python` 或 `python3`。

~~~sh
python scripts/versions.py
python scripts/versions.py --updates
~~~

本科检查请在命令末尾加 `--undergraduate`，改查 `xduugthesis.cls`。默认第一条读取当前终端的 XeLaTeX、TeX Live 年份、实际可找到的 xdupgthesis.cls 版本和路径，以及 tlmgr 本地记录。第二条额外联网查询已配置仓库的更新清单，关注 xduts 与 texlive.infra。两条都不安装或更新。缺少工具、无法解析版本或查询失败会报告未知并返回非零。仓库内无更新不能证明发行版是最新年度。跨年度升级、卸载及全量更新应另行确认。MiKTeX 请使用其管理工具。

## 自动搭建环境

下载并解压仓库，在包含 `SKILL.md` 的**仓库根目录**执行。已装好 TeX 的用户也可以跳到[手动搭建](advanced.md#手动搭建)。

先运行检测命令查看缺少的组件。下方第二条命令以**学硕**为例，会安装缺失的软件，在仓库旁新建 `my-thesis`，编译示例并用 VS Code 打开。安装可能需要联网、管理员授权、较大磁盘空间及较长时间。建议先阅读对应脚本。

**Windows PowerShell** · [查看脚本](../scripts/setup.ps1)

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\setup.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\setup.ps1 -Install -Project ..\my-thesis -Degree academic-master -Open
~~~

**macOS / Linux** · [查看脚本](../scripts/setup.sh)

~~~sh
sh scripts/setup.sh
sh scripts/setup.sh --install --project ../my-thesis --degree academic-master --open
~~~

| 选项 | Windows | macOS / Linux |
| --- | --- | --- |
| 选择安装模式 | `-Mode basic` 或 `-Mode full` | `--mode basic` 或 `--mode full` |
| 完整版只打印扩展链接 | `-NoBrowser` | `--no-browser` |
| 仅检测 | 无参数 | 无参数 |
| 按需安装 | `-Install` | `--install` |
| 新建并编译 | `-Project 路径` | `--project 路径` |
| [选择学位](templates.md#degree-guide) | `-Degree academic-master` | `--degree academic-master` |
| 编译后打开 VS Code | `-Open` | `--open` |
| 跳过编辑器与插件 | `-NoEditor` | `--no-editor` |

仅修复环境时省略新建和打开选项。新建路径应尚不存在，脚本拒绝覆盖已有目录。若编译失败，进入已创建的目录，检查 `build/main.log` 后使用下方编译命令重试。

<a id="research"></a>

### 完整科研版命令与已有工程升级

以下命令从仓库根目录执行。**新建工程** 时按系统选一条，替换路径、学位和分类名。基础版用上方命令即可，省略模式等同于 basic。full 必须指定新工程路径。是否安装缺失软件由 -Install 或 --install 控制。

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\setup.ps1 -Mode full -Install -Degree academic-master -Project ..\my-thesis -Collection "//毕业论文" -Open
~~~

~~~sh
sh scripts/setup.sh --mode full --install --degree academic-master --project ../my-thesis --collection "//毕业论文" --open
~~~

**已有工程** 请先检查待提交的源文件，再对 Codex 说「使用 $xduts-starter 给桌面已有的 xdu-thesis 补齐完整科研版，使用 Zotero 分类 //毕业论文，保留原稿，只保存本地版本」。也可直接运行下方命令。请将路径换成实际论文目录，macOS/Linux 可将 python 换成 python3。

~~~sh
python scripts/research.py ../my-thesis --install --collection "//毕业论文"
~~~

该命令会尝试保存指定范围的源码快照、注册文献导出并打开扩展入口。默认分类为 //XDUTS。已配置过导出时沿用原分类。使用 --no-browser 可只打印扩展链接。已有工程不重新编译。Git 不会定时提交，后续保存方法见[本地版本](git.md#保存西电工程的本地版本)。

**部分步骤失败时保留已生成的工程和 PDF**。检查终端中的 Git、Zotero / Better BibTeX、Connector 分项输出，仅重试缺少的步骤。Git 身份未配置时先设置自己的提交身份，再执行[本地快照命令](git.md)。文献未导出时按[文献同步说明](zotero.md)排查。扩展已安装可直接测试收藏。

浏览器收藏请继续看 [Connector 安装与验证](zotero.md#connector)。各系统的软件安装范围和 Fandol 字体说明见[平台支持](installation.md#platforms)。

## 手动搭建

### 1. 检查环境

本科请将下方 `xdupgthesis.cls` 换为 `xduugthesis.cls`，随后使用[本科新建命令](templates.md#degree-guide)创建工程，跳过第 2 步。

准备包含 XeLaTeX、latexmk、BibTeX、XDUTS 和 gbt7714 的 TeX 发行版。模板使用 Fandol 中文字体，已在 Windows 与 TeX Live 2026 环境中试编译。

~~~sh
xelatex --version
latexmk -v
kpsewhich xdupgthesis.cls
kpsewhich gbt7714.sty
~~~

最后两条命令应分别返回文件路径。如果没有输出，请通过 TeX 发行版的包管理器安装对应宏包。

### 2. 复制一份独立的论文工程

从 GitHub 下载 ZIP 并解压，或克隆此仓库。进入含有 `SKILL.md` 的仓库根目录，选择一组命令。目标目录 `../my-thesis` 应尚不存在。

**Windows PowerShell**

~~~powershell
Copy-Item -Recurse -LiteralPath ./assets/template -Destination ../my-thesis
Set-Location ../my-thesis
~~~

**macOS / Linux**

~~~sh
cp -R ./assets/template ../my-thesis
cd ../my-thesis
~~~

也可以手动复制 [assets/template](../assets/template) 整个目录，保留隐藏的 `.vscode` 和 `.gitignore`。这样论文与模板仓库各自独立。

直接复制模板会保留默认的**专硕**设置。学硕请先打开论文目录下的 `config/degree.tex`，将整行改为 `\input{config/degrees/academic-master}`。博士请使用[学位表](templates.md#degree-guide)中相应的参数替换 `academic-master`。

### 3. 一键安装 LaTeX Workshop 并打开 VS Code

先安装 VS Code，并确认终端能运行 `code --version`。在刚复制的论文目录中操作。

| 系统 | 启动方式 |
| --- | --- |
| Windows | 双击 [open-vscode.cmd](../assets/template/open-vscode.cmd)，或在 PowerShell 运行 `.\open-vscode.cmd` |
| macOS / Linux | 运行 `sh ./open-vscode.sh` |

启动脚本会检查 [LaTeX Workshop](https://marketplace.visualstudio.com/items?itemName=James-Yu.latex-workshop)（`james-yu.latex-workshop`），缺少时联网安装，已安装时保留当前版本。随后打开论文文件夹和 `main.tex`。脚本不安装 TeX 发行版。

也可以直接用 VS Code 打开含 `main.tex` 的文件夹。在扩展面板中搜索 `@recommended` 即可查看工作区推荐。仅打开文件夹不会自动安装插件。

### 4. 编译

在含有 `main.tex` 的论文目录运行

~~~sh
latexmk -xelatex -synctex=1 -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build main.tex
~~~

打开 **`build/main.pdf`** 查看结果。使用 VS Code 时，选择 **latexmk (xelatex)** 配方。随附配置会在保存时编译，PDF 预览使用编辑器标签页。

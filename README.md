# XDUTS Starter

**西安电子科技大学研究生学位论文 LaTeX 起步模板，附可选的 Codex Skill。**

[模板目录](assets/template) · [写作技能](SKILL.md) · [MIT 许可证](LICENSE)

从一份可编译的中文专业硕士示例开始，按自己的研究方向调整章节。模板包含中英文摘要、符号与缩略语表、图表索引、公式与交叉引用、BibTeX 参考文献、附录、致谢和作者简介。无需安装 Codex 即可使用。

本项目是基于 [XDUTS](https://ctan.org/pkg/xduts) 的社区示例。提交前请按所在学院的最新要求核对学位类型、封面、保密级别及页面顺序。

## 自动搭建环境

下载并解压仓库，在包含 `SKILL.md` 的**仓库根目录**执行。已装好 TeX 的用户也可以跳到[手动搭建](#手动搭建)。

先运行检测命令查看缺少的组件。第二条命令会安装缺失的软件，在仓库旁新建 `my-thesis`，编译示例并用 VS Code 打开。安装可能需要联网、管理员授权、较大磁盘空间及较长时间。建议先阅读对应脚本。

**Windows PowerShell** · [查看脚本](scripts/setup.ps1)

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\setup.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\setup.ps1 -Install -Project ..\my-thesis -Open
~~~

**macOS / Linux** · [查看脚本](scripts/setup.sh)

~~~sh
sh scripts/setup.sh
sh scripts/setup.sh --install --project ../my-thesis --open
~~~

| 选项 | Windows | macOS / Linux |
| --- | --- | --- |
| 仅检测 | 无参数 | 无参数 |
| 按需安装 | `-Install` | `--install` |
| 新建并编译 | `-Project 路径` | `--project 路径` |
| 编译后打开 VS Code | `-Open` | `--open` |
| 跳过编辑器与插件 | `-NoEditor` | `--no-editor` |

仅修复环境时省略新建和打开选项。新建路径应尚不存在，脚本拒绝覆盖已有目录。若编译失败，进入已创建的目录，检查 `build/main.log` 后使用下方编译命令重试。

### 平台支持与安装范围

- **Windows** 使用 WinGet 安装用户版 VS Code。从 [CTAN](https://mirrors.ctan.org/systems/texlive/tlnet/) 下载 TeX Live 安装包并核对 SHA-512，使用完整方案。已有 TeX Live 缺包时调用 tlmgr。
- **macOS** 需预装 Homebrew。按需安装 [MacTeX 无 GUI 版](https://formulae.brew.sh/cask/mactex-no-gui) 和 VS Code。
- **Debian / Ubuntu** 使用 apt 安装 TeX 组件，按架构获取 [VS Code 官方 deb](https://code.visualstudio.com/docs/setup/linux)（amd64 或 arm64）。发行版仓库若没有 XDUTS，请先解决宏包缺失再复查。其他 Linux 发行版可在已有环境下使用检测和编译功能。
- **路径与权限** 自动查找常用安装目录并补充脚本进程的 PATH，不重写系统配置。新安装后如命令尚未生效，请重启终端和 VS Code。安装器可能要求确认权限或协议。请以普通用户启动脚本，按需授权。
- **验证范围** Windows 与 Git Bash 已使用现有 TeX Live 试编译。不同系统上全新安装的结果取决于软件源、权限和网络。

## 手动搭建

### 1. 检查环境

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

也可以手动复制 [assets/template](assets/template) 整个目录，保留隐藏的 `.vscode` 和 `.gitignore`。这样论文与模板仓库各自独立。

### 3. 一键安装 LaTeX Workshop 并打开 VS Code

先安装 VS Code，并确认终端能运行 `code --version`。在刚复制的论文目录中操作。

| 系统 | 启动方式 |
| --- | --- |
| Windows | 双击 [open-vscode.cmd](assets/template/open-vscode.cmd)，或在 PowerShell 运行 `.\open-vscode.cmd` |
| macOS / Linux | 运行 `sh ./open-vscode.sh` |

启动脚本会检查 [LaTeX Workshop](https://marketplace.visualstudio.com/items?itemName=James-Yu.latex-workshop)（`james-yu.latex-workshop`），缺少时联网安装，已安装时保留当前版本。随后打开论文文件夹和 `main.tex`。脚本不安装 TeX 发行版。

也可以直接用 VS Code 打开含 `main.tex` 的文件夹。在扩展面板中搜索 `@recommended` 即可查看工作区推荐。仅打开文件夹不会自动安装插件。

### 4. 编译

在含有 `main.tex` 的论文目录运行

~~~sh
latexmk -xelatex -synctex=1 -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build main.tex
~~~

打开 **`build/main.pdf`** 查看结果。使用 VS Code 时，选择 **latexmk (xelatex)** 配方。随附配置会在保存时编译，PDF 预览使用编辑器标签页。

## 从哪里开始改

先复制 `config/local.example.tex` 为 `config/local.tex`，在副本中填写作者、学号和导师等信息。该文件会在公共配置之后加载，并已加入忽略规则。

| 要修改的内容 | 论文目录中的文件 |
| --- | --- |
| 学位类别、字体、前后置文件入口 | [config/metadata.tex](assets/template/config/metadata.tex) |
| 题目及个人信息 | [config/local.example.tex](assets/template/config/local.example.tex) 的本地副本 |
| 中英文摘要、符号表与缩略语表 | [frontmatter/](assets/template/frontmatter) |
| 章节顺序与宏包 | [main.tex](assets/template/main.tex) |
| 绪论、研究方法、结果与讨论、总结 | [chapters/](assets/template/chapters) |
| 插图及图表排版示例 | [figures/](assets/template/figures) 与 [results.tex](assets/template/chapters/results.tex) |
| 参考文献 | [references/thesis.bib](assets/template/references/thesis.bib) |
| 附录、致谢和作者简介 | [backmatter/](assets/template/backmatter) |

新增章节时，在 `chapters/` 创建文件，例如 `discussion.tex`，再在 `main.tex` 的相应位置加入 `\include{chapters/discussion}`。图表索引由题注生成。正式写作时请替换示例文献、占位插图和表格。

## 可选的 Codex Skill

将完整仓库目录以 `xduts-starter` 为名放入 `~/.codex/skills/`。若设置了 `CODEX_HOME`，使用其下的 `skills/` 目录。确认 `SKILL.md`、`scripts/` 和 `assets/` 位于同一级，再在自己的工作区调用。

~~~text
$xduts-starter 在新目录创建论文框架，保留身份信息占位符，编译并检查 PDF。
~~~

~~~text
$xduts-starter 只审查第二章的公式编号、符号定义和参考文献，列出问题及位置。
~~~

## 常见问题

- **找不到主文件**　确认打开的是复制出的论文目录，根目录中有 `main.tex`。
- **文献引用显示问号**　检查引用键与 `references/thesis.bib` 是否一致，查看 `build/main.blg` 后重新运行 latexmk。示例使用 BibTeX。
- **编译失败**　先看 `build/main.log` 中最早的错误。类文件版本不同时，用 `texdoc xduts` 核对选项及主文件中的兼容设置。
- **准备公开自己的工程**　检查暂存文件、提交历史和导出的 PDF。忽略规则无法撤回已经提交的个人信息。请勿上传未经授权的原始文献、实验数据或含身份信息的编译产物。

## 贡献与许可

欢迎提交 Issue 或 Pull Request。反馈排版问题时，请附系统、TeX 发行版、最小复现示例和脱敏后的首条错误。

本仓库原创模板示例、配置和技能说明采用 [MIT License](LICENSE)。XDUTS、字体及其他第三方依赖按需另行安装，各自遵循原许可证。

# 安装与首次使用

[返回首页](../README.md) · [提示词大全](prompts.md) · [常见问题](troubleshooting.md)

想先看到 PDF，先[安装 Skill](#install)，再选择[本科](#undergraduate)或[研究生](#graduate)基础版。直接用脚本请看[命令行指南](advanced.md)。

<a id="modes"></a>

## 先选安装模式

| 模式 | 适合谁 | 会做什么 |
|---|---|---|
| **基础版 basic（默认）** | 先写论文、编译 PDF | 检查 TeX Live 或 MacTeX、XDUTS、BibTeX、VS Code 和 LaTeX Workshop。新建工程并编译，不启动文献或 Git 流程 |
| **完整科研版 full** | 想从浏览器收藏文献并保存写作版本 | 基础版加 Zotero、Better BibTeX 分类导出、浏览器 Connector 安装引导和 Git 本地源码快照 |

两种模式都支持本科、学硕、专硕、学博、专博。**第一次只想看到 PDF，选基础版即可。** 后续可以在原工程[补齐完整科研版](advanced.md#research)，无需重建。

完整科研版需要 Python 3.9+ 和有效的 Git 提交身份。Windows 可用 WinGet 按需安装 Git 和 Zotero，并尝试安装 Better BibTeX。macOS、Linux 请先安装并启动已启用 Better BibTeX 的 Zotero，脚本可用 Homebrew 或 apt-get 补装 Git。浏览器扩展由本人确认安装。脚本不会登录账号、创建远程仓库或推送论文。

## 第一次使用，给 Codex 发两条消息

准备好能操作本机文件、运行命令的 Codex。第一步所有人通用，第二步只选一段提示词，基础版按学位选，完整科研版替换示例中的学位。安装软件可能需要联网和管理员授权，首次安装完整 TeX Live 请预留磁盘空间和下载时间。已有论文请直接看[已有工程](templates.md#existing)。

<a id="install"></a>

### 第一步　安装 Skill

复制整段到 Codex。同一台电脑通常只需要安装一次。

~~~text
https://github.com/12xiaohai/xduts-starter.git

请把这个完整仓库安装为当前用户的 xduts-starter Skill。
确认 SKILL.md、scripts 和 assets 在同一层目录。
如果已经安装，先检查版本，保留我的本地修改。
这一步只安装 Skill，不创建论文工程。
~~~

安装完成后新开对话，输入 `$xduts-starter` 查看能否选中。找不到时重启 Codex，再按[手动安装说明](installation.md#skill-install)检查目录。

### 第二步　选择一种模式，创建工程

#### 完整科研版（以学硕为例）

~~~text
使用 $xduts-starter 完整科研版（full），在桌面新建 xdu-thesis，
创建西安电子科技大学学硕毕业论文工程。请按需安装依赖、编译并打开 VS Code。
将 Zotero 个人库“毕业论文”分类通过 Better BibTeX 自动导出到工程，
打开 Zotero Connector 官方安装页，告诉我如何确认扩展和测试收藏。
初始化 Git 并保存一次本地源码快照，不推送。请分别报告 PDF、文献导出、
浏览器扩展和 Git 的实际状态。已有同名目录时不要覆盖。
~~~

将“学硕”换成自己的学位类型即可。完成后按[浏览器收藏验收步骤](zotero.md#connector)检查。下面两条是基础版示例，无需重复执行。

<a id="undergraduate"></a>

#### 基础版 · 本科毕业设计（论文）

~~~text
使用 $xduts-starter，在桌面新建 xdu-thesis，创建西安电子科技大学
本科毕业设计（论文）工程，使用 undergraduate 和 xduugthesis 文档类。
按需安装编译环境、VS Code 和 LaTeX Workshop，保留个人信息占位符。
编译并检查 build/main.pdf，用 VS Code 打开工程。不要覆盖已有目录。
~~~

本科示例按校内指导设置。把 `config/shared.example.tex` 复制为 `config/shared.tex`，填写题目、专业。把 `config/local.example.tex` 复制为 `config/local.tex`，填写学院、班级号、学号、姓名和指导教师。已有副本请直接编辑。校外指导请按学院要求核对校内外导师字段。此入口用于毕业论文，开题报告另用 `xduugtp`。

<a id="graduate"></a>

#### 基础版 · 学硕、专硕、学博和专博

**学硕直接复制下面这段。** 其他同学将“学术型硕士（学硕）”换成“专业型硕士（专硕）”“学术型博士（学博）”或“专业型博士（专博）”。省略学位时，脚本默认创建专硕工程。

~~~text
使用 $xduts-starter，在桌面新建 xdu-thesis 文件夹，
创建西安电子科技大学学术型硕士（学硕）毕业论文 LaTeX 工程。
检测并按需安装 TeX Live、XDUTS、VS Code 和 LaTeX Workshop。
保留个人资料占位符，编译示例，用 VS Code 打开论文工程。
请检查学位类型和 PDF，告诉我文件位置。遇到编译错误请查看日志并修复。
如果目标目录已存在，请保留原文件，不要覆盖。
~~~

### 怎么确认创建成功

1. 在 VS Code 左侧找到 `main.tex` 和 `chapters/`。如果只看到 `SKILL.md` 和 `scripts/`，请打开桌面的 `xdu-thesis` 目录。
2. 本科请打开 `main.tex`，核对首个文档类命令为 `\documentclass{xduugthesis}`。研究生打开 `config/degree.tex`。学硕应指向 `config/degrees/academic-master`，对应[硕士、学术](../assets/template/config/degrees/academic-master.tex)。
3. 打开 `build/main.pdf`，核对封面、题名页和目录。示例中的“待填写”需要自行补充。修改 `chapters/introduction.tex` 中的一句话并保存，确认 PDF 更新。

<a id="platforms"></a>

## 平台支持与安装范围

**西文字体**　检测到 Times New Roman、Arial 和 Consolas 时使用 XDUTS 的 tac 组合，否则使用 TeX Gyre（gyre）。替代字体可能改变断行和页数，正式提交前请按学院要求检查字体与版式。

**中文字体兼容性**　[CTAN 已将 Fandol 移入旧版归档](https://ctan.org/pkg/fandol)。部分新发行版可能没有这套字体。仅在选择 -Install 或 --install 且找不到 FandolSong-Regular.otf 时，脚本会从 CTAN 归档下载字体，校验 SHA-256 后将缺失的 OTF 文件复制到当前用户 TEXMFHOME 下的 fonts/opentype/xduts-fandol，不覆盖现有文件。Unix 需要 curl、unzip 和 sha256sum 或 shasum。如校验失败请暂停安装并核对上游变更。仅体检不会下载或写入字体。

- **Windows** 使用 WinGet 安装用户版 VS Code。从 [CTAN](https://mirrors.ctan.org/systems/texlive/tlnet/) 下载 TeX Live 安装包并核对 SHA-512，使用完整方案。已有 TeX Live 缺包时调用 tlmgr。
- **macOS** 需预装 Homebrew。按需安装 [MacTeX 无 GUI 版](https://formulae.brew.sh/cask/mactex-no-gui) 和 VS Code。
- **Debian / Ubuntu** 使用 apt 安装 TeX 组件，按架构获取 [VS Code 官方 deb](https://code.visualstudio.com/docs/setup/linux)（amd64 或 arm64）。发行版仓库若没有 XDUTS，请先解决宏包缺失再复查。其他 Linux 发行版可在已有环境下使用检测和编译功能。
- **路径与权限** 自动查找常用安装目录并补充脚本进程的 PATH，不重写系统配置。新安装后如命令尚未生效，请重启终端和 VS Code。安装器可能要求确认权限或协议。请以普通用户启动脚本，按需授权。
- **验证范围** Windows 与 Git Bash 已使用现有 TeX Live 试编译。不同系统上全新安装的结果取决于软件源、权限和网络。

<a id="skill-install"></a>

## 手动安装 Codex Skill

将完整仓库目录以 `xduts-starter` 为名放入 `~/.codex/skills/`。若设置了 `CODEX_HOME`，使用其下的 `skills/` 目录。确认 `SKILL.md`、`scripts/` 和 `assets/` 位于同一级，再在自己的工作区调用。

~~~text
$xduts-starter 在新目录创建论文框架，保留身份信息占位符，编译并检查 PDF。
~~~

~~~text
$xduts-starter 只审查第二章的公式编号、符号定义和参考文献，列出问题及位置。
~~~

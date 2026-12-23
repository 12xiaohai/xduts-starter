# XDUTS Starter

用两条消息，让 Codex 帮你搭建西安电子科技大学 LaTeX 论文工程，编译出第一份 PDF。

支持**本科、学硕、专硕、学博、专博**。从开题到毕业论文，可以沿用同一个工程、文献库和图片目录。

[提示词大全](docs/prompts.md) · [开题与中期](docs/stages.md) · [已有论文](docs/templates.md#existing) · [常见问题](docs/troubleshooting.md)

## 第一次使用

准备一个能操作本机文件、运行命令的 Codex。第一次安装 TeX Live 需要联网，请预留下载时间和磁盘空间。安装程序可能需要你确认权限。

<a id="skill-install"></a>

### 1. 安装 Skill

复制下面整段，发给 Codex。同一台电脑通常只需安装一次。

~~~text
https://github.com/12xiaohai/xduts-starter.git

请把这个完整仓库安装为当前用户的 xduts-starter Skill。
确认 SKILL.md、scripts 和 assets 在同一层目录。
如果已经安装，先检查版本，保留我的本地修改。
这一步只安装 Skill，不创建论文工程。
~~~

<a id="undergraduate"></a>

### 2. 创建论文工程

安装完成后**新开一个对话**。下面以专硕为例，把“专业型硕士（专硕）”换成你的学位即可。本科同学也可以直接用[本科专用提示词](docs/prompts.md#undergraduate)。

~~~text
使用 $xduts-starter 基础版，在桌面新建 xdu-thesis，
创建西安电子科技大学专业型硕士（专硕）毕业论文 LaTeX 工程。
检测并按需安装 TeX Live、XDUTS、VS Code 和 LaTeX Workshop。
保留个人信息占位符，编译示例，用 VS Code 打开工程。
核对学位和 PDF，告诉我文件位置。报错时请查看日志并排查。
如果已有同名目录，请停止，不要覆盖。
~~~

**怎么知道成功了？** 在 VS Code 中找到 `main.tex` 和 `chapters/`，再打开 `build/main.pdf`，核对封面、学位和目录。下一步可以[修改中英文题目](docs/prompts.md#edit)。

<a id="existing"></a>

找不到 Skill 时，先重启 Codex。仍未识别请看[安装指南](docs/installation.md#skill-install)。已有工程请直接[继续写作](docs/templates.md#existing)，无需重建。

<a id="modes"></a>

## 基础版和完整科研版怎么选？

| 你的需求 | 选择 |
|---|---|
| 先编译论文、写开题或准备中期 | **基础版**（默认） |
| 还要从浏览器收藏文献、自动导出 BibTeX、保存本地 Git 版本 | [完整科研版](docs/prompts.md#full) |

两种模式都支持写作辅助、科研绘图和盲审。阶段报告和部分辅助工具需要 Python 3.9+。完整科研版还需要 Git 提交身份，浏览器扩展由本人确认安装。具体安装范围见[平台说明](docs/installation.md#platforms)。

<a id="research"></a><a id="connector"></a>

可以随时在原工程[补齐完整科研版](docs/advanced.md#research)，再按[浏览器收藏步骤](docs/zotero.md#connector)验证同步。

<a id="stages"></a><a id="degree-guide"></a><a id="从哪里开始改"></a><a id="模板来源与学校推荐依据"></a>

## 开题、中期和毕业论文

| 阶段 | 本科 | 学硕、专硕、学博、专博 |
|---|---|---|
| 开题 | 开题报告 | 开题报告表 |
| 中期 | 整理稿，按学院要求转填 | 中期考核报告表 |
| 毕业 | 毕业设计（论文） | 学位论文 |

[开题与中期指南](docs/stages.md)介绍怎样复用研究目标、对照进度、导出章节素材。修改题目、切换学位或查找学校依据，请看[模板指南](docs/templates.md)。

研究生阶段报告使用社区模板，提交前请核对学院最新表格。盲审草稿仍需本人检查签名、图片、正文和 PDF 属性。

<a id="writing"></a><a id="checks"></a><a id="workflows"></a><a id="保存西电工程的本地版本"></a><a id="自动搭建环境"></a><a id="手动搭建"></a><a id="版本检查"></a>

## 按任务查文档

| 你想做什么 | 去哪里看 |
|---|---|
| 直接复制一段话给 Codex | [提示词大全](docs/prompts.md) |
| 检测已有环境、安装 Skill、了解平台与字体要求 | [安装指南](docs/installation.md) |
| 修改封面、切换学位、导入其他学校模板 | [学位与模板](docs/templates.md) |
| 生成大纲、跨对话续写、学术审阅、用 CSV 绘图 | [写作与绘图](docs/writing.md) |
| 收藏文献、配置 Better BibTeX、手动导入文献库 | [Zotero 文献管理](docs/zotero.md) |
| 保存本地版本、比较修改、恢复章节副本 | [Git 版本管理](docs/git.md) |
| 检查引用、排查编译错误、生成并检查盲审草稿 | [体检与盲审](docs/review.md) |
| 查看版本、直接运行脚本或手动编译 | [命令行指南](docs/advanced.md) |

## 常见问题

先查[常见问题](docs/troubleshooting.md)。如果需要[提交 Issue](https://github.com/12xiaohai/xduts-starter/issues)，请附系统、TeX 发行版、最小复现示例和脱敏后的第一条错误。请勿公开个人信息或未发表论文。

## 作者与许可

由 **阿海同学** 开发与维护。欢迎提交 Issue 或 Pull Request。

感谢 [XDUTS](https://github.com/note286/xduts)、[xdupgtp](https://github.com/note286/xdupgtp) 和 [xdupgtm](https://github.com/dlct-wzx/xdupgtm) 的开发者。

本仓库原创模板示例、配置和技能说明采用 [MIT License](LICENSE)。XDUTS、字体及其他第三方依赖按需另行安装，各自遵循原许可证。

[模板目录](assets/template) · [Skill 说明](SKILL.md) · [MIT 许可证](LICENSE)

# XDUTS Starter

用 Codex 或命令行创建西安电子科技大学 LaTeX 论文工程，支持 **本科、学硕、专硕、学博、专博**。工程基于 [XDUTS](https://ctan.org/pkg/xduts)，包含中英文摘要、章节、图表、公式、参考文献、附录和 VS Code 编译配置。

[开题、中期与阶段复用](#stages) · [大纲、续写、审稿与绘图](#writing) · [体检与盲审检查](#checks) · [选择安装模式](#modes) · [安装 Zotero Connector](#connector) · [本科快速开始](#undergraduate) · [已有论文，切换学位或生成盲审稿](#existing) · [不用 Codex，直接运行脚本](#自动搭建环境) · [修改论文内容](#从哪里开始改) · [Zotero 和 Git](#workflows) · [常见问题](#常见问题)

<a id="modes"></a>
## 先选安装模式

| 模式 | 适合谁 | 会做什么 |
|---|---|---|
| **基础版 basic（默认）** | 先写论文、编译 PDF | 检查 TeX Live 或 MacTeX、XDUTS、BibTeX、VS Code 和 LaTeX Workshop。新建工程并编译，不启动文献或 Git 流程 |
| **完整科研版 full** | 想从浏览器收藏文献并保存写作版本 | 基础版加 Zotero、Better BibTeX 分类导出、浏览器 Connector 安装引导和 Git 本地源码快照 |

两种模式都支持本科、学硕、专硕、学博、专博。**第一次只想看到 PDF，选基础版即可。** 后续可以在原工程[补齐完整科研版](#research)，无需重建。

完整科研版需要 Python 3.9+ 和有效的 Git 提交身份。Windows 可用 WinGet 按需安装 Git 和 Zotero，并尝试安装 Better BibTeX。macOS、Linux 请先安装并启动已启用 Better BibTeX 的 Zotero，脚本可用 Homebrew 或 apt-get 补装 Git。浏览器扩展由本人确认安装。脚本不会登录账号、创建远程仓库或推送论文。

## 第一次使用，给 Codex 发两条消息

准备好能操作本机文件、运行命令的 Codex。第一步所有人通用，第二步只选一段提示词，基础版按学位选，完整科研版替换示例中的学位。安装软件可能需要联网和管理员授权，首次安装完整 TeX Live 请预留磁盘空间和下载时间。已有论文请直接看[已有工程](#existing)。

### 第一步　安装 Skill

复制整段到 Codex。同一台电脑通常只需要安装一次。

~~~text
https://github.com/12xiaohai/xduts-starter.git

请把这个完整仓库安装为当前用户的 xduts-starter Skill。
确认 SKILL.md、scripts 和 assets 在同一层目录。
如果已经安装，先检查版本，保留我的本地修改。
这一步只安装 Skill，不创建论文工程。
~~~

安装完成后新开对话，输入 `$xduts-starter` 查看能否选中。找不到时重启 Codex，再按[手动安装说明](#skill-install)检查目录。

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

将“学硕”换成自己的学位类型即可。完成后按[浏览器收藏验收步骤](#connector)检查。下面两条是基础版示例，无需重复执行。

<a id="undergraduate"></a>
#### 基础版 · 本科毕业设计（论文）

~~~text
使用 $xduts-starter，在桌面新建 xdu-thesis，创建西安电子科技大学
本科毕业设计（论文）工程，使用 undergraduate 和 xduugthesis 文档类。
按需安装编译环境、VS Code 和 LaTeX Workshop，保留个人信息占位符。
编译并检查 build/main.pdf，用 VS Code 打开工程。不要覆盖已有目录。
~~~

本科示例按校内指导设置。把 `config/shared.example.tex` 复制为 `config/shared.tex`，填写题目、专业。把 `config/local.example.tex` 复制为 `config/local.tex`，填写学院、班级号、学号、姓名和指导教师。已有副本请直接编辑。校外指导请按学院要求核对校内外导师字段。此入口用于毕业论文，开题报告另用 `xduugtp`。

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
2. 本科请打开 `main.tex`，核对首个文档类命令为 `\documentclass{xduugthesis}`。研究生打开 `config/degree.tex`。学硕应指向 `config/degrees/academic-master`，对应[硕士、学术](assets/template/config/degrees/academic-master.tex)。
3. 打开 `build/main.pdf`，核对封面、题名页和目录。示例中的“待填写”需要自行补充。修改 `chapters/introduction.tex` 中的一句话并保存，确认 PDF 更新。

<a id="existing"></a>
## 已有工程，继续写作或切换学位

打开已有论文文件夹，把下面的路径换成你的实际位置。只想修改题目时，可以这样说。

~~~text
使用 $xduts-starter，在桌面已有的 xdu-thesis 工程中，
将中文题目改为“面向校园场景的无线网络优化研究”，同步修改英文题目。
保留学位类型和个人信息，重新编译并检查封面。不要新建工程。
~~~

如果之前误选了专硕，使用下面这条消息切换。新版工程包含 `config/degree.tex`。旧版工程请先看[迁移说明](#degree-guide)。

~~~text
使用 $xduts-starter，将桌面 xdu-thesis 工程从专硕切换为学硕。
保留现有章节、文献和个人配置。检查一级学科、中英文名称及二级学科，
缺失信息请列出，不要猜测。分别生成正式稿和盲审草稿，
告诉我两个 PDF 的位置，并列出仍需人工检查的匿名信息。
~~~

正式稿在 `build/main.pdf`，盲审草稿在 `build/blind/blind.pdf`。**送审前仍需人工检查正文、图片、成果和 PDF 属性。**

<a id="stages"></a>
## 从开题到中期，再到毕业论文

**第一步选学位，第二步选阶段。** 基础版、完整科研版均可用。阶段工具需要 Python 3.9+、XeLaTeX、latexmk 和 BibTeX。建议沿用同一份 XDUTS Starter 工程，不必为每个阶段重装软件。已有工程先保留原稿。

| 学位 | 开题 | 中期 | 毕业论文 |
|---|---|---|---|
| 本科 | XDUTS 的 xduugtp | **中期检查整理稿**，按学院要求转填 | xduugthesis |
| 学硕、专硕、学博、专博 | xdupgtp 开题报告表 | xdupgtm 中期考核报告表 | xdupgthesis |

研究生报告使用独立的社区模板，首次编译按需下载对应文档类。学硕、专硕、学博、专博分别选用 ma、mp、da、dp。开题模板类标注版本为 2022 年，**提交前请逐页比对最新表格**，尤其是专业实践、导师栏、签名页和页数。可查阅[学硕](https://gr.xidian.edu.cn/info/1047/5087.htm)、[专硕](https://gr.xidian.edu.cn/info/1047/5086.htm)、[学博](https://gr.xidian.edu.cn/info/1047/7160.htm)、[专博](https://gr.xidian.edu.cn/info/1047/7803.htm)和[本科教务处历史表格](https://jwc.xidian.edu.cn/info/1022/1810.htm)。以当年学院通知为准。详见[上游来源、固定版本和许可](assets/stages/README.md)。

### 直接发给 Codex

装好 Skill 后，按当前阶段选择。将专硕换成你的学位，替换工程目录和题目即可。

**开题 · 新建或继续已有工程**

~~~text
使用 $xduts-starter，在桌面 xdu-thesis 为西电专硕准备开题报告。
如果还没有工程，按基础版检测并按需安装缺少的编译依赖，创建专硕工程。
已有目录先核实学位并保留原稿。题目为“形状记忆合金热驱动弹热制冷研究”。
初始化阶段材料，按需下载并校验开题文档类。只整理研究问题、方案和计划，
不虚构文献、实验结果或评审意见。编译开题 PDF，报告实际路径和待填字段。
如果缺少指定字体，另外生成标明用途的预览稿。
~~~

**中期 · 对照原计划填写实际进展**

~~~text
使用 $xduts-starter，在桌面 xdu-thesis 继续做中期考核。
先读取开题目标、计划和我指定的进度记录，列出计划、实际证据、差异和下一步。
只写入有依据的进展，缺失内容列为待补。保留原开题稿和已有文献库。
按需下载并校验中期文档类，编译中期 PDF。导师评价、签名、考核结论留空。
本科只生成中期整理稿，并提醒我对照学院检查表。
~~~

**毕业论文 · 有选择地复用资料**

~~~text
使用 $xduts-starter，把桌面 xdu-thesis 的开题研究背景、文献综述和
中期已完成工作分别导出为独立章节素材。核对引用键、实际数据和时态，
列出建议插入位置。先不改正文，也不要把计划当成结果。
~~~

### 文件在哪里，改一次会影响哪些阶段

- 在工程的 config/shared.tex 填题目、专业，在 config/local.tex 填姓名、学号、学院和导师。没有副本时从对应的 .example.tex 复制。报告构建时读取形如 `title = {题目}` 的字段，复杂宏需人工核对。默认不向盲审入口引入阶段资料。
- 在 `private/stages/details.tex` 补充选题来源、校外导师及专业实践信息。分别在 `proposal/local.tex` 和 `midterm/local.tex`（相对 private/stages）填写日期，长题目可分两行。各阶段的 `body.tex` 控制正文顺序。
- 在 `private/stages/materials/` 编辑下表列出的 .tex 片段。两个报告均读取 goals，修改后重新编译会同步变化。提交前另存当时的 PDF 和源码。如需保持旧稿不变，将相应片段另存为独立文件，并在旧稿 body.tex 中用 `\input{...}` 指向副本。
- 图片用工程根目录的 `figures/`，数据可保存在 `private/data/`。报告与论文共享 `references/thesis.bib` 和已配置的 Zotero 导出，无需重新注册。开题在 review.tex 中用 `\cite{实际引用键}`，模板自动排参考文献。中期若有引用且学院允许，在 body.tex 中取消 `\stageReferences` 所在行的注释。开题初稿可以暂时没有引用，提交前请补齐并逐条核实。
- `private/` 和 `build/` 不在默认 Git 源码快照内，请另行安全备份。导出到 chapters 的副本可能进入下次本地快照，先检查隐私。不要上传阶段文件或真实材料到公开仓库。

| 材料名（省略 .tex） | 内容 | 默认使用位置 |
|---|---|---|
| goals | 研究目标与内容 | 开题、中期 |
| background、review、methods、foundation | 背景、综述、方法和研究基础 | 开题 |
| plan | 原定时间表 | 开题、本科中期，研究生中期对照用 |
| completed、changes、next、outputs | 实际进展、偏差、下一步和成果 | 中期 |

### 可选命令行操作

以下从 Skill 根目录运行。新建专硕示例，已有工程跳过第一行。已初始化时跳过第二行。重复初始化、导出同名文件会停止。

~~~sh
python scripts/thesis.py create ../xdu-thesis --degree professional-master
python scripts/stages.py init ../xdu-thesis
python scripts/stages.py build ../xdu-thesis proposal --fetch
python scripts/stages.py build ../xdu-thesis midterm --fetch
python scripts/stages.py export ../xdu-thesis review
python scripts/stages.py export ../xdu-thesis completed
python scripts/thesis.py build ../xdu-thesis
~~~

- 本科新建时用 `--degree undergraduate`，两条报告命令去掉 `--fetch`。本科开题需要 xduugtp.cls。本科中期 PDF 会标明整理稿。
- 研究生首次用 `--fetch` 从固定提交下载所需的 .cls 到 `private/stages/classes/`，校验通过后复用，后续可离线构建。网络受限时按[上游链接](assets/stages/README.md)手动保存同版本的 xdupgtp.cls 或 xdupgtm.cls。脚本不会覆盖校验失败的文件。
- 研究生原版要求 Times New Roman、SimSun、SimHei、KaiTi 和 STZhongsong。缺字体可在 build 命令末尾加 `--preview`，以 Fandol 和 TeX Gyre 预览，分页可能变化。正常输出为 `build/proposal/proposal.pdf` 和 `build/midterm/midterm.pdf`，预览目录分别为 `build/proposal-preview/` 和 `build/midterm-preview/`。不要直接编辑 build 中的生成文件。VS Code 原论文编译入口保持不变。
- export 每次复制一个材料到 `chapters/reused/`。例如检查并修订综述副本后，在绪论中加入 `\input{chapters/reused/review}` 再编译论文。之后修改开题综述不会自动改动这份副本。切换学位请新建工程迁移，避免表格与学位不匹配。
- 云端工作流仅使用示例资料，研究生报告检查替代字体版本，不能据此认定 Windows 字体版或学校格式审核通过。

## 模板来源与学校推荐依据

本科使用 [XDUTS 手册第 3.3 节](https://mirror.math.princeton.edu/pub/CTAN/macros/xetex/latex/xduts/xduts.pdf#page=4) 的 xduugthesis。请对照当年《本科生毕业设计（论文）工作手册》和所在学院要求检查成稿。下方研究生院说明仅适用于研究生。

[西电研究生院下载页](https://gr.xidian.edu.cn/info/1047/5087.htm) 的附件《西安电子科技大学研究生学位论文 LaTeX 模板（2024.04 修订，TeX Live / MiKTeX / MacTeX 专用，推荐）》是 TXT 说明。它推荐使用 XDUTS 的研究生文档类 xdupgthesis。本仓库使用该类，工程结构、自动化脚本和盲审处理由社区项目提供。学校对底层模板的推荐不代表对本工具或成稿的认证。提交前请核对[专硕资料](https://gr.xidian.edu.cn/info/1047/5086.htm)、对应学位和本学院当年通知。选项见 [XDUTS 手册](https://mirrors.cloud.tencent.com/CTAN/macros/xetex/latex/xduts/xduts.pdf) 第 6 节。

<a id="degree-guide"></a>
## 选择学位与输出稿件

以下参数供命令行用户使用。通过 Codex 操作时，直接说学位类型即可。

| 类型 | 参数 | 需核对的信息 |
|---|---|---|
| 本科 | undergraduate | 专业、班级号、学号、指导教师 |
| 专硕 | professional-master | 学位类别、领域、校内外导师 |
| 学硕 | academic-master | 一级学科及英文名、二级学科 |
| 学博 | academic-doctor | 一级学科及英文名、二级学科 |
| 专博 | professional-doctor | 学位类别、领域、校内外导师 |

**本科新建命令** 从包含 SKILL.md 的仓库根目录执行，按系统二选一。

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\setup.ps1 -Install -Project ..\my-thesis -Degree undergraduate -Open
~~~

~~~sh
sh scripts/setup.sh --install --project ../my-thesis --degree undergraduate --open
~~~

仅复制本科工程可用 `python scripts/thesis.py create ../my-thesis --degree undergraduate`，需 Python 3.9+。脚本先复制通用文件，再应用[本科专用文件](assets/undergraduate)。本科和研究生的入口与封面字段不同，跨类型迁移请新建工程后复制正文和文献，不要只改 degree.tex。

**研究生新建与切换** 新建工程时给下方 Windows 命令追加 `-Degree academic-master`，Unix 追加 `--degree academic-master`。只改变学位类型，不猜测专业、学位名称和保密级别。以下第一条仅用于已有研究生工程，后两条编译命令也适用于本科。均从技能根目录执行，按需替换工程路径。Python 辅助命令需 3.9+。

~~~sh
python scripts/thesis.py degree ../my-thesis --degree academic-master
python scripts/thesis.py build ../my-thesis --mode formal
python scripts/thesis.py build ../my-thesis --mode blind
~~~

- **正式稿** 从 main.tex 编译到 build/main.pdf，读取 config/shared.tex 和 config/local.tex。
- **盲审草稿** 从 blind.tex 编译到 build/blind/blind.pdf。读取共用题目和学科，跳过 local.tex，替换作者、学号和导师字段，清空职称、致谢及简介正文，设置 PDF 作者为空。两个入口共用相同的章节和文献库。直接编译主文件始终得到正式稿。无 Python 时可在工程中运行 `latexmk -xelatex -outdir=build/blind blind.tex`。
- **送审前** 核对实际 PDF 的封面、声明和签名、页眉、正文、自引、成果、截图、附录、文件名及文档属性。正文中的个人信息不会被自动识别。若需保留匿名成果，按学院要求另编匿名简介并在 config/blind.tex 指定。只提交检查后的 PDF。
- **旧工程** 建议在新目录按相应学位创建新版，再迁移章节、题目、图表、文献与个人资料。不要覆盖旧稿。将旧 local.tex 中的题目移到 shared.tex，避免两版标题不同。检查自定义 metadata.tex 中是否写入了签名、个人信息或覆盖学位的设置。

<a id="writing"></a>
## 大纲、续写、审稿与绘图

两种安装模式均可使用。脚本需要 Python 3.9+，从含 SKILL.md 的目录运行。将 ../my-thesis 换成实际工程路径。

~~~text
使用 $xduts-starter 继续桌面 xdu-thesis 的论文。先读上次进度。
我是专硕，研究方向为形状记忆合金热驱动弹热制冷。
根据我提供的装置与测量方案，拟定实验研究大纲，说明每章需要的证据。
先生成独立的章节草稿，不替换现有正文。完成后记录进度和下一步。
~~~

### 1. 保存进度与跨对话续写

~~~sh
python scripts/writing.py note ../my-thesis --done "已核对温度传感器型号" --next "补充标定记录"
python scripts/writing.py resume ../my-thesis
~~~

note 追加带时间的记录。下次告诉 Codex「读取进度，继续上次的工作」。resume 读取 .thesis/outline.md 和 .thesis/progress.md。只在记录时写入，无后台进程。新版默认忽略 .thesis/，备份和恢复副本需另行保管。旧工程请把 /.thesis/ 加到 .gitignore。

### 2. 个性化大纲与章节

~~~sh
python scripts/writing.py outline ../my-thesis --kind experiment --topic "形状记忆合金热驱动弹热制冷"
~~~

脚本按学位给出写作提示，生成 .thesis/outline.md 和 chapters/plan/ 下的独立章节。可选 experiment（实验）、algorithm（算法）、engineering（工程）、simulation（仿真）、theory（理论）。默认六章仅为建议。要自拟目录，在同一条命令后重复传入 --chapter "绪论" --chapter "实验装置与标定" 等，列出完整目录。Codex 可根据课题材料逐章拟题。

确认后运行 `python scripts/writing.py activate ../my-thesis`。只有主文件和示例章节仍与当前模板一致时才能启用。原入口保存在 .thesis/main.before-plan.tex。已有论文请逐章合并，不要删除原稿。同名大纲不会被覆盖。请补齐真实正文和引用后再检查成稿。

### 3. 学术表达与逻辑审查

~~~text
使用 $xduts-starter 只审阅第四章。按文件与行号、原句、问题、依据和建议改写列出问题。
检查术语、变量、单位、对比基线和因果推断。保留实验数值和引用。
把证据不足与语言问题分开，不直接修改原文。
~~~

--language 只标记重复表述、口语化、绝对化和需要量化的说法。逻辑、实验依据和摘要一致性由 Codex 对照用户材料复核，缺少证据时标为待核实。

### 4. 编译前检查源码

~~~sh
python scripts/preflight.py ../my-thesis --language
python scripts/preflight.py ../my-thesis --blind
~~~

默认从 main.tex 跟踪常用的 input 和 include，--blind 从 blind.tex 起步。报告标明文件和行号。检查重复标签、未定义引用、空引用、文献键、缺失图片、图表题注和标签、疑似示例残留。错误返回 1，只有提示时返回 0。配置中的默认占位符可能已被本地值覆盖，复杂宏与自定义路径可能误报或漏报。最后请做[编译、日志和盲审 PDF 检查](#checks)。

### 5. 对比历史与恢复章节副本

需先有[本地快照](#保存西电工程的本地版本)。先看 history，可用提交号替换 HEAD。下面比较最近一次提交与当前已跟踪文件，再导出该提交的 results.tex。

~~~sh
python scripts/writing.py history ../my-thesis
python scripts/writing.py diff ../my-thesis HEAD
python scripts/writing.py recover ../my-thesis HEAD chapters/results.tex
~~~

用 diff ../my-thesis 旧提交号 --to 新提交号比较两次提交。recover 支持 chapters、frontmatter、backmatter 中的 .tex 文件，副本写入 .thesis/recovered/提交号/原路径，已有副本和当前稿件均受保护。Git 无法找回从未提交的文件。

### 6. TikZ 流程图和 PGFPlots 数据图

~~~text
使用 $xduts-starter，从我提供的 CSV 读取驱动温度和制冷温差，
保留原始数据与单位，画折线图并在第四章引用。不要插补数据。
重新编译，检查坐标轴、题注、编号和是否超出版心。
~~~

第一条生成流程图。第二条需要自备 UTF-8 CSV，包含 x 和 y 两列，路径相对于命令执行位置。

~~~sh
python scripts/writing.py plot ../my-thesis flow workflow --caption "实验流程" --step "传感器标定" --step "采集数据" --step "误差分析"
python scripts/writing.py plot ../my-thesis line cooling --caption "驱动温度与制冷温差" --csv ../my-thesis/data/run.csv --x x --y y
~~~

数据图支持 line、scatter、bar。按原行序读取有限数值，拒绝缺失和非数值。建议使用含单位的实际列名。流程图支持 2 至 8 个短步骤。图源保存在 figures/图名.tex。原 CSV 不变，数据点会写入图源，更新 CSV 后请用新图名重建。提交图源前检查数据能否公开。

新版首次绘图会生成 config/plots.tex。旧工程请在导言区加入 `\usepackage{tikz,pgfplots}` 和 `\pgfplotsset{compat=1.18}`。命令行只生成图源，按需将下面两行放到对应章节，不用再套 figure 环境。

~~~tex
实验流程见图\ref{fig:workflow}。
\input{figures/workflow}
~~~

云端编译使用虚构测试点，仅用于验证排版。

<a id="checks"></a>
## 体检、文献校验与盲审检查

直接给 Codex 发送下面这段话，把目录换成自己的工程即可。

~~~text
使用 $xduts-starter 对桌面 xdu-thesis 工程做只读体检。
检查编译环境、文献库和已有日志，列出错误位置及中文修复建议。
检查盲审 PDF，只报告敏感字段类型和页码。不要安装软件或修改原文。
列出未验证的项目，不要把旧文献副本视为已同步。
~~~

以下命令需 Python 3.9+，在含 SKILL.md 的仓库根目录执行。将 ../my-thesis 换成实际论文目录。基础编译不依赖这些检查工具。

### 1. 环境体检与中文诊断

~~~sh
python scripts/doctor.py
python scripts/doctor.py "../my-thesis" --full
~~~

第一条检查当前磁盘余量、TeX 命令、文档类、字体、VS Code 和 LaTeX Workshop。无工程时默认检查研究生类，本科可加 --undergraduate。指定工程后自动识别类型，同时检查文献库、正式稿和盲审稿已有的 .log、.blg 日志。诊断会标明日志行号和原始线索，提示如何处理缺包、缺字、命令拼写、引用异常、重复标签和内容越界。

第二条的 --full 额外检查 Git、Zotero 本地接口及 Better BibTeX 导出。基础版去掉 --full。不用编辑器时加 --no-editor。仅显式追加 --network 时探测 CTAN、GitHub 与 Zotero 网站。体检不会安装软件或改写论文。

返回 0 表示已检查项未发现阻断问题，非零请查看提示。无日志不能证明编译成功，旧日志也可能过期。修复后请重新编译。分享诊断前删除私人路径和正文。

### 2. 文献结构和同步状态

体检只读。使用 thesis.py sync 或 build 时也会检查常见 BibTeX 结构。括号或引号未闭合、字段分隔错误、重复键会阻止合并。题名、年份、作者或编者缺失会提示核对。复杂宏等特殊语法仍以 BibTeX 实际编译为准。此检查不验证 DOI 或文献真实性。

要验证实际同步，在 Zotero 目标分类加入一篇新文献，保持 Zotero 运行。将下面的分类名和引用键换成真实值。此命令会注册或重新调度导出，可能新建缺失的分类。

~~~sh
python scripts/zotero.py "../my-thesis" --collection "//毕业论文" --expect-key yourActualKey
~~~

需要观察到 private/bbt.bib 新建或更新，并在该文件中找到指定键。只在手写库中找到不算通过。内容未变时插件可能不重写文件，20 秒未观察到更新将提示待确认。请核对 Automatic exports 设置。未传 --expect-key 时只检查导出文件更新及结构，空库不能证明真实文献已同步。

### 3. 本地检查盲审 PDF

~~~sh
python -m pip install "pypdf>=5"
python scripts/thesis.py build "../my-thesis" --mode blind
python scripts/privacy.py "../my-thesis"
~~~

缺少 pypdf 时才需第一条。已有 PDF 可跳过编译，用 --pdf "实际文件路径" 指定稿件。默认检查 build/blind/blind.pdf。脚本从 config/local.tex 的常见字段提取姓名、导师、学号及班级号。可在工程 private/privacy.txt 中每行补充一个敏感词，如英文名或邮箱。规范化后少于两个字符的词会跳过。不要上传隐私词表。

脚本检查各页可提取文字、文档属性及 XMP。结果只列字段类型和 PDF 物理页码，不打印命中内容。退出码 0 表示检查范围内未命中，1 表示疑似风险，2 表示缺关键词、无文本页或检查未完成。发现风险时也要检查报告中的无文本页。扫描件、签名、截图、附件、文件名及提取不完整的文字仍需人工复核。工具不保证通过学校匿名审查。

### 4. 五种学位的真实编译测试

[查看 GitHub Actions](https://github.com/12xiaohai/xduts-starter/actions/workflows/compile.yml)。每次推送、拉取请求或手动触发后，TeX Live 分别编译本科、学硕、专硕、学博和专博的正式稿与盲审稿。测试检查 PDF 文件头、文献输出和编译日志。只使用仓库示例与虚构信息。打开对应运行的 Artifacts 下载样例和日志，保留 7 天。请按具体提交查看运行结果。云端 Linux 编译不能替代 Windows 安装验收、Zotero 实机同步或学院格式审核。

## 版本检查

在含 `SKILL.md` 的仓库根目录执行，按实际环境使用 `python` 或 `python3`。

~~~sh
python scripts/versions.py
python scripts/versions.py --updates
~~~

本科检查请在命令末尾加 `--undergraduate`，改查 `xduugthesis.cls`。默认第一条读取当前终端的 XeLaTeX、TeX Live 年份、实际可找到的 xdupgthesis.cls 版本和路径，以及 tlmgr 本地记录。第二条额外联网查询已配置仓库的更新清单，关注 xduts 与 texlive.infra。两条都不安装或更新。缺少工具、无法解析版本或查询失败会报告未知并返回非零。仓库内无更新不能证明发行版是最新年度。跨年度升级、卸载及全量更新应另行确认。MiKTeX 请使用其管理工具。

## 自动搭建环境

下载并解压仓库，在包含 `SKILL.md` 的**仓库根目录**执行。已装好 TeX 的用户也可以跳到[手动搭建](#手动搭建)。

先运行检测命令查看缺少的组件。下方第二条命令以**学硕**为例，会安装缺失的软件，在仓库旁新建 `my-thesis`，编译示例并用 VS Code 打开。安装可能需要联网、管理员授权、较大磁盘空间及较长时间。建议先阅读对应脚本。

**Windows PowerShell** · [查看脚本](scripts/setup.ps1)

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\setup.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\setup.ps1 -Install -Project ..\my-thesis -Degree academic-master -Open
~~~

**macOS / Linux** · [查看脚本](scripts/setup.sh)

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
| [选择学位](#degree-guide) | `-Degree academic-master` | `--degree academic-master` |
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

该命令会尝试保存指定范围的源码快照、注册文献导出并打开扩展入口。默认分类为 //XDUTS。已配置过导出时沿用原分类。使用 --no-browser 可只打印扩展链接。已有工程不重新编译。Git 不会定时提交，后续保存方法见[本地版本](#保存西电工程的本地版本)。

**部分步骤失败时保留已生成的工程和 PDF**。检查终端中的 Git、Zotero / Better BibTeX、Connector 分项输出，仅重试缺少的步骤。Git 身份未配置时先设置自己的提交身份，再执行下方 snapshot 命令。文献未导出时按[文献同步说明](#workflows)排查。扩展已安装可直接测试收藏。

<a id="connector"></a>
### 安装和验证 Zotero Connector

1. 完整版在 Windows 尝试识别默认浏览器并打开 [Chrome 商店](https://chromewebstore.google.com/detail/zotero-connector/ekhagklcjbdpajgpjgmbionohlpdbjgc) 或 [Edge 商店](https://microsoftedge.microsoft.com/addons/detail/nmhdhpibnnopknkmonacoephklnflpho)。其他情况打开 [Zotero 官方下载页](https://www.zotero.org/download/)，找到 Zotero Connector。Firefox 也从此处安装。Safari 用户安装 Zotero 后，在 Safari 设置的扩展面板中启用。
2. 在日常查文献的浏览器和用户配置中确认添加扩展。只想打开安装入口时运行 `python scripts/research.py --connector-only`。打开页面不代表已安装，脚本不会自动确认权限。
3. 保持 Zotero 桌面端运行，打开一篇论文的详情页，点击 Connector 图标，将文献保存到前面配置的分类。确认 Zotero 中出现该文献，再等待 `private/bbt.bib` 中出现对应引用键。
4. 在正文写入 `\cite{实际引用键}`，保存并重新编译，核对 PDF 的引用和参考文献。Connector 负责收藏，Better BibTeX 负责导出，添加文献不会自动改写正文。若收藏成功却没有导出，检查保存分类和 Better BibTeX 的 Automatic exports。

### 平台支持与安装范围

**西文字体**　检测到 Times New Roman、Arial 和 Consolas 时使用 XDUTS 的 tac 组合，否则使用 TeX Gyre（gyre）。替代字体可能改变断行和页数，正式提交前请按学院要求检查字体与版式。

**中文字体兼容性**　[CTAN 已将 Fandol 移入旧版归档](https://ctan.org/pkg/fandol)。部分新发行版可能没有这套字体。仅在选择 -Install 或 --install 且找不到 FandolSong-Regular.otf 时，脚本会从 CTAN 归档下载字体，校验 SHA-256 后将缺失的 OTF 文件复制到当前用户 TEXMFHOME 下的 fonts/opentype/xduts-fandol，不覆盖现有文件。Unix 需要 curl、unzip 和 sha256sum 或 shasum。如校验失败请暂停安装并核对上游变更。仅体检不会下载或写入字体。

- **Windows** 使用 WinGet 安装用户版 VS Code。从 [CTAN](https://mirrors.ctan.org/systems/texlive/tlnet/) 下载 TeX Live 安装包并核对 SHA-512，使用完整方案。已有 TeX Live 缺包时调用 tlmgr。
- **macOS** 需预装 Homebrew。按需安装 [MacTeX 无 GUI 版](https://formulae.brew.sh/cask/mactex-no-gui) 和 VS Code。
- **Debian / Ubuntu** 使用 apt 安装 TeX 组件，按架构获取 [VS Code 官方 deb](https://code.visualstudio.com/docs/setup/linux)（amd64 或 arm64）。发行版仓库若没有 XDUTS，请先解决宏包缺失再复查。其他 Linux 发行版可在已有环境下使用检测和编译功能。
- **路径与权限** 自动查找常用安装目录并补充脚本进程的 PATH，不重写系统配置。新安装后如命令尚未生效，请重启终端和 VS Code。安装器可能要求确认权限或协议。请以普通用户启动脚本，按需授权。
- **验证范围** Windows 与 Git Bash 已使用现有 TeX Live 试编译。不同系统上全新安装的结果取决于软件源、权限和网络。

## 手动搭建

### 1. 检查环境

本科请将下方 `xdupgthesis.cls` 换为 `xduugthesis.cls`，随后使用上方[本科新建命令](#degree-guide)创建工程，跳过第 2 步。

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

直接复制模板会保留默认的**专硕**设置。学硕请先打开论文目录下的 `config/degree.tex`，将整行改为 `\input{config/degrees/academic-master}`。博士请使用[学位表](#degree-guide)中相应的参数替换 `academic-master`。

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

将 `config/shared.example.tex` 复制为 `config/shared.tex` 填写两版共用的题目和学科。再复制 `config/local.example.tex` 为 `config/local.tex`，在副本中填写作者、学号和导师等信息。该文件会在公共配置之后加载，并已加入忽略规则。

| 要修改的内容 | 论文目录中的文件 |
| --- | --- |
| 字体、前后置文件入口 | [config/metadata.tex](assets/template/config/metadata.tex) |
| 共用题目及学科 | [config/shared.example.tex](assets/template/config/shared.example.tex) 的本地副本 |
| 正式稿个人信息 | [config/local.example.tex](assets/template/config/local.example.tex) 的本地副本 |
| 中英文摘要、符号表与缩略语表 | [frontmatter/](assets/template/frontmatter) |
| 章节顺序与宏包 | [main.tex](assets/template/main.tex) |
| 绪论、研究方法、结果与讨论、总结 | [chapters/](assets/template/chapters) |
| 插图及图表排版示例 | [figures/](assets/template/figures) 与 [results.tex](assets/template/chapters/results.tex) |
| 参考文献 | [references/thesis.bib](assets/template/references/thesis.bib) |
| 附录、致谢和作者简介 | [backmatter/](assets/template/backmatter) |

新增章节时，在 `chapters/` 创建文件，例如 `discussion.tex`，再在 `main.tex` 的相应位置加入 `\include{chapters/discussion}`。图表索引由题注生成。正式写作时请替换示例文献、占位插图和表格。

<a id="skill-install"></a>
## 手动安装 Codex Skill

将完整仓库目录以 `xduts-starter` 为名放入 `~/.codex/skills/`。若设置了 `CODEX_HOME`，使用其下的 `skills/` 目录。确认 `SKILL.md`、`scripts/` 和 `assets/` 位于同一级，再在自己的工作区调用。

~~~text
$xduts-starter 在新目录创建论文框架，保留身份信息占位符，编译并检查 PDF。
~~~

~~~text
$xduts-starter 只审查第二章的公式编号、符号定义和参考文献，列出问题及位置。
~~~

<a id="workflows"></a>
## 可选工作流

可以直接对 Codex 说

~~~text
使用 $xduts-starter 创建西电专业硕士论文工程。为我启用本地 Git 版本管理，
每次修改并验证成功后保存一个版本，不推送。我的 Zotero 文献已导出为
桌面的 group.bib，请复制到工程的 private/zotero.bib，合并后编译。
~~~

这些操作用 Python 3.9+ 标准库。基础搭建仍使用原脚本，不依赖 Python。以下从仓库根目录运行，按实际环境替换 python 或 python3 和工程路径。

### Zotero 与 Better BibTeX 自动同步

可以直接告诉 Codex

~~~text
使用 $xduts-starter，在桌面新建西电专硕论文工程，按需安装编译环境、
Zotero 和 Better BibTeX。将个人库的“毕业论文”分类自动同步到该工程，
保留手写文献，检查自动导出和编译结果。没有文献时不要编造条目。
~~~

Windows 需要 Python 3.9+。下列命令二选一。新建示例默认专硕，本科请在第一条命令末尾加 `-Degree undergraduate`，学硕加 `-Degree academic-master`。新建工程时先编译基础示例，再配置文献。已有工程或上次仅文献步骤失败时只运行第二条。

~~~powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\setup.ps1 -Install -Project ..\my-thesis -Zotero -Collection "//毕业论文" -Open
python scripts/zotero.py ../my-thesis --install --collection "//毕业论文"
~~~

- 省略 -Zotero 保持原流程。--install 仅支持 Windows，先检测本机接口，缺少客户端时使用 WinGet 安装 DigitalScholar.Zotero。首次使用可让脚本尝试建立默认配置。已有 Zotero 未启用插件时请先正常退出，脚本不会强制结束进程。
- 从 [Better BibTeX 官方发行页](https://github.com/retorquere/zotero-better-bibtex/releases/latest) 获取最新版，核对 GitHub SHA-256 和插件 ID。在单一标准配置且 Zotero 已退出时尝试将 XPI 放入 extensions，不覆盖原插件。启动后等待最多 90 秒验证接口。不同版本可能要求确认、重启或手动启用。多配置或未加载时，按输出路径在 Zotero「工具 → 插件 → 齿轮 → 从文件安装插件」确认，随后重新运行配置。旧版客户端请先核对插件兼容性。
- 在已运行并启用插件的 Windows、macOS 或 Linux 上，使用 `python scripts/zotero.py ../my-thesis --collection "//毕业论文"`。单独运行 `python scripts/zotero.py` 仅检测接口版本。
- 脚本调用 [Better BibTeX 本地接口](https://retorque.re/zotero-better-bibtex/exporting/json-rpc/) 注册个人库分类，缺少时会新建。默认 //XDUTS，支持 //毕业论文/综述。只同步所选分类，不递归。手写文献保留在 references/thesis.bib，分类导出到 private/bbt.bib，注册信息保存在 private/bbt.json。不要手改导出文件。同步是 Zotero 到本地工程的单向导出，不开通云同步。
- **验证** 在分类中添加一条真实文献，等导出完成，查看 private/bbt.bib 中的引用键。在正文用 `\cite{实际引用键}` 引用，保存编译，或运行 `python scripts/thesis.py build ../my-thesis` 检查重复键后编译。XDUTS 直接读取两个库，无需合并。仅正文中引用的条目通常才出现在 PDF。导出不会主动触发 PDF 编译。
- **延迟或空分类** 等待 20 秒未观察到新导出会报告待导出。请在 Zotero 的 Better BibTeX 设置中检查 [Automatic exports](https://retorque.re/zotero-better-bibtex/exporting/auto/)，选择 On change 或手动运行一次。已有文件只证明本地有副本，不能确认最新一次导出完成。Zotero 关闭时可使用最后的副本。
- **迁移和停用** 老工程在 config/metadata.tex 加载 local.tex 之前插入下行，确认 local.tex 没有另设 bib-resource。已有 combined.bib 或未登记的 bbt.bib 时先备份并核对文献是否已转入目标分类，再把旧文件移出该路径。移动工程、更换分类或停用时，先在 Automatic exports 移除原任务，再将 bbt.bib 和 bbt.json 移到备份目录。重新注册时用新路径。

~~~tex
\IfFileExists{private/bbt.bib}{\xdusetup{info={bib-resource={references/thesis.bib,private/bbt.bib}}}}{}
~~~

### 手动导入文献（与自动模式二选一）

1. 在西电工程中新建 private 目录。将 Zotero 中选定的分类导出为 UTF-8 BibTeX，保存到 private/zotero.bib。只导出文献条目，避免包含附件、本地路径与笔记。若使用 Better BibTeX，可把自动导出目标直接设为此文件。复制来的文件只代表复制时的版本。
2. 执行下面任一命令。sync 合并手写库和导出库，build 每次合并成功后再调用 latexmk。两份原文件均保留。

~~~sh
python scripts/thesis.py sync ../my-thesis
python scripts/thesis.py build ../my-thesis
~~~

3. 在正文使用导出的引用键，例如 `\cite{yourKey}`。在 build/main.blg 和 PDF 中检查结果。VS Code 默认保存编译使用上次合并结果，更新任一文献库后请重新运行 sync 或 build。

生成的 private/combined.bib 仅供编译，已忽略整个 private 目录。结构与字段检查范围见[文献校验](#checks)。重复键或空导出会中止合并，请修复后重试。要停用时把 combined.bib 移出该路径，重新编译即可恢复手写库。旧版工程可将下行插入 config/metadata.tex 的 local.tex 加载语句之前。先检查本地配置没有覆盖 bib-resource。

~~~tex
\IfFileExists{private/combined.bib}{\xdusetup{info={bib-resource={private/combined.bib}}}}{}
~~~

### 保存西电工程的本地版本

先安装 Git 并设置自己的提交身份。在新工程首次运行时自动初始化本地仓库，后续按需执行。只在执行命令时保存，不在后台监控。

~~~sh
python scripts/thesis.py snapshot ../my-thesis -m "完成绪论初稿"
git -C ../my-thesis log --oneline
git -C ../my-thesis show HEAD:chapters/introduction.tex
~~~

保存 main.tex、模板配置与启动文件、三个正文及前后置目录的 tex 文件、references/thesis.bib 和 figures 中常用图片及 tex 文件。排除 config/local.tex、config/shared.tex、private、build 和其他未列入的文件。正文、作者简介、插图本身也可能包含敏感资料，提交前请检查。已有暂存内容时停止，提交失败后检查 git status。不会创建远程仓库或上传。请另行备份私有文献、个人配置和原始数据，同盘历史无法防止磁盘损坏。

### 使用其他高校模板

内置模板只有西电。其他高校使用你提供的可信、解压好的干净模板目录。下面的路径和入口名仅作示例。

~~~sh
python scripts/thesis.py create ../other-thesis --template ../school-template --entry thesis.tex
~~~

入口须位于模板根目录，默认 main.tex。目标必须是新目录。复制时跳过 .git、private、build、local.tex、shared.tex、.env 和 .ssh，拒绝符号链接及目录联接。复制前请检查其他隐藏文件、个人资料、脚本和许可。此操作不执行模板代码。依赖、编译命令和提交要求遵循该校模板说明。省略 --template 可只复制西电工程，不安装或编译。

## 常见问题

- **找不到主文件**　确认打开的是复制出的论文目录，根目录中有 `main.tex`。
- **文献引用显示问号**　检查引用键与 `references/thesis.bib` 是否一致，查看 `build/main.blg` 后重新运行 latexmk。示例使用 BibTeX。
- **编译失败**　先看 `build/main.log` 中最早的错误。类文件版本不同时，用 `texdoc xduts` 核对选项及主文件中的兼容设置。
- **准备公开自己的工程**　检查暂存文件、提交历史和导出的 PDF。忽略规则无法撤回已经提交的个人信息。请勿上传未经授权的原始文献、实验数据或含身份信息的编译产物。

## 贡献与许可

欢迎提交 Issue 或 Pull Request。反馈排版问题时，请附系统、TeX 发行版、最小复现示例和脱敏后的首条错误。

本仓库原创模板示例、配置和技能说明采用 [MIT License](LICENSE)。XDUTS、字体及其他第三方依赖按需另行安装，各自遵循原许可证。

[模板目录](assets/template) · [Skill 说明](SKILL.md) · [MIT 许可证](LICENSE)

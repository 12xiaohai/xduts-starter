# 学位、模板与已有论文

[返回首页](../README.md) · [提示词大全](prompts.md) · [常见问题](troubleshooting.md)

已有论文请先确认目录和学位。涉及阶段报告时，请同时查看[阶段资料迁移说明](stages.md)。

<a id="existing"></a>

## 已有工程，继续写作或切换学位

打开已有论文文件夹，把下面的路径换成你的实际位置。只想修改题目时，可以这样说。

~~~text
使用 $xduts-starter，在桌面已有的 xdu-thesis 工程中，
将中文题目改为“面向校园场景的无线网络优化研究”，同步修改英文题目。
保留学位类型和个人信息，重新编译并检查封面。不要新建工程。
~~~

如果之前误选了专硕，使用下面这条消息切换。新版工程包含 `config/degree.tex`。旧版工程请先看[迁移说明](templates.md#degree-guide)。

~~~text
使用 $xduts-starter，将桌面 xdu-thesis 工程从专硕切换为学硕。
保留现有章节、文献和个人配置。检查一级学科、中英文名称及二级学科，
缺失信息请列出，不要猜测。分别生成正式稿和盲审草稿，
告诉我两个 PDF 的位置，并列出仍需人工检查的匿名信息。
~~~

正式稿在 `build/main.pdf`，盲审草稿在 `build/blind/blind.pdf`。**送审前仍需人工检查正文、图片、成果和 PDF 属性。**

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

仅复制本科工程可用 `python scripts/thesis.py create ../my-thesis --degree undergraduate`，需 Python 3.9+。脚本先复制通用文件，再应用[本科专用文件](../assets/undergraduate)。本科和研究生的入口与封面字段不同，跨类型迁移请新建工程后复制正文和文献，不要只改 degree.tex。

**研究生新建与切换** 新建工程时给[自动搭建命令](advanced.md#自动搭建环境)的 Windows 版本追加 `-Degree academic-master`，Unix 追加 `--degree academic-master`。只改变学位类型，不猜测专业、学位名称和保密级别。以下第一条仅用于已有研究生工程，后两条编译命令也适用于本科。均从技能根目录执行，按需替换工程路径。Python 辅助命令需 3.9+。

~~~sh
python scripts/thesis.py degree ../my-thesis --degree academic-master
python scripts/thesis.py build ../my-thesis --mode formal
python scripts/thesis.py build ../my-thesis --mode blind
~~~

- **正式稿** 从 main.tex 编译到 build/main.pdf，读取 config/shared.tex 和 config/local.tex。
- **盲审草稿** 从 blind.tex 编译到 build/blind/blind.pdf。读取共用题目和学科，跳过 local.tex，替换作者、学号和导师字段，清空职称、致谢及简介正文，设置 PDF 作者为空。两个入口共用相同的章节和文献库。直接编译主文件始终得到正式稿。无 Python 时可在工程中运行 `latexmk -xelatex -outdir=build/blind blind.tex`。
- **送审前** 核对实际 PDF 的封面、声明和签名、页眉、正文、自引、成果、截图、附录、文件名及文档属性。正文中的个人信息不会被自动识别。若需保留匿名成果，按学院要求另编匿名简介并在 config/blind.tex 指定。只提交检查后的 PDF。
- **旧工程** 建议在新目录按相应学位创建新版，再迁移章节、题目、图表、文献与个人资料。不要覆盖旧稿。将旧 local.tex 中的题目移到 shared.tex，避免两版标题不同。检查自定义 metadata.tex 中是否写入了签名、个人信息或覆盖学位的设置。

## 从哪里开始改

将 `config/shared.example.tex` 复制为 `config/shared.tex` 填写两版共用的题目和学科。再复制 `config/local.example.tex` 为 `config/local.tex`，在副本中填写作者、学号和导师等信息。该文件会在公共配置之后加载，并已加入忽略规则。

| 要修改的内容 | 论文目录中的文件 |
| --- | --- |
| 字体、前后置文件入口 | [config/metadata.tex](../assets/template/config/metadata.tex) |
| 共用题目及学科 | [config/shared.example.tex](../assets/template/config/shared.example.tex) 的本地副本 |
| 正式稿个人信息 | [config/local.example.tex](../assets/template/config/local.example.tex) 的本地副本 |
| 中英文摘要、符号表与缩略语表 | [frontmatter/](../assets/template/frontmatter) |
| 章节顺序与宏包 | [main.tex](../assets/template/main.tex) |
| 绪论、研究方法、结果与讨论、总结 | [chapters/](../assets/template/chapters) |
| 插图及图表排版示例 | [figures/](../assets/template/figures) 与 [results.tex](../assets/template/chapters/results.tex) |
| 参考文献 | [references/thesis.bib](../assets/template/references/thesis.bib) |
| 附录、致谢和作者简介 | [backmatter/](../assets/template/backmatter) |

新增章节时，在 `chapters/` 创建文件，例如 `discussion.tex`，再在 `main.tex` 的相应位置加入 `\include{chapters/discussion}`。图表索引由题注生成。正式写作时请替换示例文献、占位插图和表格。

<a id="workflows"></a>

## 使用其他高校模板

以下命令在 Skill 根目录运行，需 Python 3.9+。

内置模板只有西电。其他高校使用你提供的可信、解压好的干净模板目录。下面的路径和入口名仅作示例。

~~~sh
python scripts/thesis.py create ../other-thesis --template ../school-template --entry thesis.tex
~~~

入口须位于模板根目录，默认 main.tex。目标必须是新目录。复制时跳过 .git、private、build、local.tex、shared.tex、.env 和 .ssh，拒绝符号链接及目录联接。复制前请检查其他隐藏文件、个人资料、脚本和许可。此操作不执行模板代码。依赖、编译命令和提交要求遵循该校模板说明。省略 --template 可只复制西电工程，不安装或编译。

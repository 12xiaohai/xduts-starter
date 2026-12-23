# 开题、中期与材料复用

[返回首页](../README.md) · [提示词大全](prompts.md) · [常见问题](troubleshooting.md)

[直接复制阶段提示词](prompts.md#reports) · [模板来源与许可](../assets/stages/README.md)

<a id="stages"></a>

## 从开题到中期，再到毕业论文

**第一步选学位，第二步选阶段。** 基础版、完整科研版均可用。阶段工具需要 Python 3.9+、XeLaTeX、latexmk 和 BibTeX。建议沿用同一份 XDUTS Starter 工程，不必为每个阶段重装软件。已有工程先保留原稿。

| 学位 | 开题 | 中期 | 毕业论文 |
|---|---|---|---|
| 本科 | XDUTS 的 xduugtp | **中期检查整理稿**，按学院要求转填 | xduugthesis |
| 学硕、专硕、学博、专博 | xdupgtp 开题报告表 | xdupgtm 中期考核报告表 | xdupgthesis |

研究生报告使用独立的社区模板，首次编译按需下载对应文档类。学硕、专硕、学博、专博分别选用 ma、mp、da、dp。开题模板类标注版本为 2022 年，**提交前请逐页比对最新表格**，尤其是专业实践、导师栏、签名页和页数。可查阅[学硕](https://gr.xidian.edu.cn/info/1047/5087.htm)、[专硕](https://gr.xidian.edu.cn/info/1047/5086.htm)、[学博](https://gr.xidian.edu.cn/info/1047/7160.htm)、[专博](https://gr.xidian.edu.cn/info/1047/7803.htm)和[本科教务处历史表格](https://jwc.xidian.edu.cn/info/1022/1810.htm)。以当年学院通知为准。详见[上游来源、固定版本和许可](../assets/stages/README.md)。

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
- 研究生首次用 `--fetch` 从固定提交下载所需的 .cls 到 `private/stages/classes/`，校验通过后复用，后续可离线构建。网络受限时按[上游链接](../assets/stages/README.md)手动保存同版本的 xdupgtp.cls 或 xdupgtm.cls。脚本不会覆盖校验失败的文件。
- 研究生原版要求 Times New Roman、SimSun、SimHei、KaiTi 和 STZhongsong。缺字体可在 build 命令末尾加 `--preview`，以 Fandol 和 TeX Gyre 预览，分页可能变化。正常输出为 `build/proposal/proposal.pdf` 和 `build/midterm/midterm.pdf`，预览目录分别为 `build/proposal-preview/` 和 `build/midterm-preview/`。不要直接编辑 build 中的生成文件。VS Code 原论文编译入口保持不变。
- export 每次复制一个材料到 `chapters/reused/`。例如检查并修订综述副本后，在绪论中加入 `\input{chapters/reused/review}` 再编译论文。之后修改开题综述不会自动改动这份副本。切换学位请新建工程迁移，避免表格与学位不匹配。
- 云端工作流仅使用示例资料，研究生报告检查替代字体版本，不能据此认定 Windows 字体版或学校格式审核通过。

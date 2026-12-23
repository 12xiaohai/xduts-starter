---
name: xduts-starter
description: 制作西电本科开题、中期整理稿和研究生开题报告、中期考核表，跨阶段复用研究资料。为西安电子科技大学 XDUTS 本科和研究生论文创建通用 LaTeX 框架，维护章节、公式、图表、文献、前后置材料和 VS Code 编译配置。支持从零检测和安装 TeX Live、XDUTS、VS Code 与 LaTeX Workshop，自动生成工程、编译验证及打开编辑器。支持 TeX Live 和 XDUTS 版本检测、本科、学硕、专硕、学博、专博选择、正式稿与盲审草稿编译。支持跨对话进度记录、个性化大纲、学术表达和源码预检、Git 章节恢复、TikZ 流程图及 CSV 科研绘图。支持中文环境体检、日志诊断、文献校验、盲审 PDF 隐私检查、基础版与完整科研版、Zotero Connector 浏览器扩展安装引导、Windows 按需安装 Zotero 与 Better BibTeX、配置分类自动导出、合并手动导出的 BibTeX、保存论文 Git 本地版本，以及从用户提供的其他高校 LaTeX 模板新建工程。适用于新建工程、续写、审查或编译论文。
---

# XDUTS 本科和研究生论文工作流

按用户指定的范围工作。咨询时说明操作或问题，审阅时报告证据，需要搭建或写稿时才改文件。用用户的提交要求及适用院系的现行文件核对格式。

## 体检与匿名检查

- 命令见 [检查说明](docs/review.md#checks)。用 python "<技能目录>/scripts/doctor.py" "<工程目录>" 做只读体检，完整科研版加 --full。无工程时省略路径，本科加 --undergraduate。仅需要联网诊断时才加 --network。按日志行号给出修复建议。
- 只读审查不注册导出。要求实际同步时核对分类，用 zotero.py --expect-key 核验新条目。导出未更新或空库不算同步成功。结构检查不验证文献真实性。
- 盲审稿使用 scripts/privacy.py "<工程目录>"，指定 PDF 时加 --pdf 路径。不上传论文或复述身份值。缺依赖、缺少关键词及无文本页标为未完成，图像、签名和附件另行复核。按对应提交确认云端编译结果。

## 安装模式

- 默认基础版 basic。新建西电完整科研版时使用 -Mode full 或 --mode full，附加 -Collection "//分类名" 或 --collection "//分类名"。安装授权、平台依赖、Git 本地快照范围见 [完整科研版指南](docs/advanced.md#research)。完整科研版会包含一次 Git 本地保存。不要重复调用单独安装步骤。
- 已有西电工程升级时先核对快照范围和原导出分类，运行 python "<技能目录>/scripts/research.py" "<工程目录>" --collection "//分类名"。仅授权安装时追加 --install。部分失败时在原工程仅重试缺少的步骤。
- 仅要 Zotero Connector 用 scripts/research.py --connector-only，禁止打开浏览器时追加 --no-browser。扩展由用户在常用浏览器确认，按 [验收步骤](docs/zotero.md#connector) 区分已打开入口、已安装、收藏成功、分类导出和实际引用。不要报告未经验证的状态。

## 选择学校与工作流

- 西电按下方流程。其他学校只用用户指定的干净模板，按 [其他高校模板](docs/templates.md#workflows) 的 create --template 导入。先核对入口、模板说明和编译要求，跳过西电 setup、配置替换及专用脚本。缺少模板时索取学校、学位和模板来源。
- 以下可选操作使用技能目录下 scripts/thesis.py，参数为工程绝对路径。先检测 Python 3.9+，详细命令、限制与旧工程迁移见 [模板迁移](docs/templates.md#degree-guide)、[文献管理](docs/zotero.md)和[Git 版本](docs/git.md)。不要将 Python 作为基础搭建的前提。
- 自动同步时阅读 [Zotero 自动同步说明](docs/zotero.md)。Windows 新建工程用 -Zotero -Collection "//分类名"。已有工程运行 python "<技能目录>/scripts/zotero.py" "<工程目录>" --collection "//分类名"。仅授权安装时分别追加 -Install 或 --install。默认个人库 //XDUTS，缺少时会创建。macOS/Linux 使用已运行的插件，不传 --install。不要自行选择全库、强退 Zotero、修改内部数据库或覆盖旧导出。
- 区分版本检测、注册、首次导出与变更验证。检查 private/bbt.bib 和手写库，使用 thesis.py build 编译。没有实际变更证据时仅报告注册和文件状态。若需用户确认插件，在原工程继续，避免重复新建。没有条目时不要编造。仅提供静态 .bib 时沿用 private/zotero.bib 和 sync 合并流程。
- 仅当用户要求版本管理或备份时，在每次约定的工作完成后检查拟提交的文件及隐私范围，再用 snapshot 保存，报告提交号及未纳入的内容。已暂存、身份缺失或冲突时保留现状，说明原因。不要推送或更改全局 Git 设置。要恢复时先查看历史，优先将指定版本导出到新位置。

## 开题、中期和资料复用

- 先读 [阶段指南](docs/stages.md#stages)。仅西电 Starter 工程适用。报告需要 Python 3.9+。区分本科、学硕、专硕、学博和专博。新项目按原基础版或完整版流程创建，已有工程检查学位，不重复创建或切换。初始化只执行一次 `python scripts/stages.py init "<工程>"`。已有 private/stages 时查看 degree.txt 和现有内容，不重置。
- 按需读取 config/shared.tex、config/local.tex、private/stages/details.tex 和本阶段 local.tex，资料与计划写在 private/stages/materials 下，排版入口为 proposal/body.tex 或 midterm/body.tex。先检查已有文件，已提交的开题稿需冻结相关片段或另存快照。中期逐项对照 goals、plan 与用户提供的证据，分开记录 completed、changes、next、outputs。不要编造结果、文献、导师意见、签名、分数及结论。
- 在技能目录调用 `python scripts/stages.py build "<工程>" proposal` 或将 proposal 换成 midterm。研究生按需加 --fetch 下载校验固定文档类。缺少原版字体时加 --preview，说明仅为替代字体稿。本科开题使用 xduugtp，本科中期只能提供整理稿，按当年学院表格转填。检查各自 build 子目录中的 PDF、日志、引用、长标题、表格和空白意见栏。报告阶段、学位、预览状态、输出路径与待核实字段。不能拿 main.pdf 代替报告。
- 论文复用用 `python scripts/stages.py export "<工程>" review`，其他材料名见[阶段指南](docs/stages.md)。逐份检查 chapters/reused 副本中的个人信息、时态、引用和证据后按用户要求合入。不能将阶段入口或带身份的整份报告自动并入盲审。private 中的材料未纳入默认 Git 快照，提醒另行备份。

## 西电版本、学位与审稿

- 依据和命令见[学位说明](docs/templates.md)和[版本检查](docs/advanced.md#版本检查)。搭建前后在 Python 3.9+ 可用时运行 python "<技能目录>/scripts/versions.py"。需要查询更新时追加 --updates。区分本地版本、仓库更新和发行版年份，报告未知项。不要自行卸载或全量更新。
- 本科毕业设计（论文）使用 undergraduate，Windows 传 -Degree undergraduate，Unix 传 --degree undergraduate，仅复制用 scripts/thesis.py create "<新目录>" --degree undergraduate。检查 xduugthesis.cls，版本检测追加 --undergraduate。确认专业、班级号、学号及导师，示例按校内指导配置。本科开题使用下方独立阶段命令。本科与研究生之间新建独立工程后迁移内容，禁止仅修改 degree.tex。
- 专硕 professional-master、学硕 academic-master、学博 academic-doctor、专博 professional-doctor。仅说博士时确认类型，已有工程保留原类型。新建时附加 -Degree 或 --degree 和对应值。切换新版已有工程用 scripts/thesis.py degree "<工程目录>" --degree 类型。检查实际学位、领域或学科、导师和保密级别。
- 共用题目和学科写入 config/shared.tex，按 shared.example.tex 创建。身份资料仅放 config/local.tex。生成盲审草稿用 scripts/thesis.py build "<工程目录>" --mode blind，核对 build/blind/blind.pdf。正式稿用 --mode formal，核对 build/main.pdf。旧工程缺少盲审入口时不要拿正式稿充当盲审稿。逐项检查 PDF 属性、封面、声明签名、正文、图表、成果和附录中的身份线索，披露未检查项，不保证匿名合规。

## 从零搭建或补齐环境

以当前 SKILL.md 所在目录为技能根目录，脚本路径相对该目录。先看用户需求，普通改稿不触发软件安装。安装细节见[安装指南](docs/installation.md)和[命令行指南](docs/advanced.md)。

1. 识别操作系统、现有发行版与 PATH，先执行 Windows 的 powershell -NoProfile -ExecutionPolicy Bypass -File "<技能目录>/scripts/setup.ps1" 或 macOS/Linux 的 sh "<技能目录>/scripts/setup.sh"。默认仅检测。只要命令行编译时加入 -NoEditor 或 --no-editor。
2. 用户要求安装时说明缺少的组件、安装范围和磁盘需求。按权限策略在需要时请求授权，成功检测的组件直接复用。TeX Live 完整安装可能耗时较长，跟踪同一安装进程，等待完成。遇到交互授权、许可证或网络问题说明具体阻塞，不跳过校验，不重复启动安装器。
3. 从零完整搭建时，给上述命令追加 Windows 参数 -Install -Project "<新工程绝对路径>" -Open，或 Unix 参数 --install --project "<新工程绝对路径>" --open。安装已齐备可省略安装选项。无桌面环境省略打开选项。在目标父目录存在、目标目录尚不存在时运行。不要在技能目录内部生成论文。
4. 目标已存在时仅运行环境检测或授权的安装，不传创建参数。对用户指定的空目录复制模板。已有内容的工程先检查入口，不覆盖文件。在工程目录按[手动编译说明](docs/advanced.md#手动搭建)编译，再按需打开编辑器。失败后若已生成目录，保留日志，修复后直接重新编译。
5. 脚本会为当前进程补全常见路径。安装后在新终端复查命令。若仍缺 PATH，先查实际二进制位置，用户要求持久化时仅向用户环境追加已确认的缺失路径，保留原值并验证，避免覆盖系统 PATH。
6. 检查 build/main.pdf、main.log 和参考文献日志。报告实际安装与复用的组件、输出文件和未验证项。只有明确请求打开编辑器才使用打开选项。尚未满足系统支持条件时报告具体原因，避免错误宣称完成。

## 建立工程

1. 判定用户需要新模板还是在原稿上工作。先找主文档和项目说明，检查版本控制状态。对已有文稿沿用现有类、路径和命名，保留未提交改动。
2. 研究生手动新建时将本技能的 assets/template 整个复制到用户选择的空目录，包括隐藏配置。不要在技能安装目录写论文。检查 kpsewhich xdupgthesis.cls、xelatex、latexmk、bibtex 可用。先编译原样例，再逐步接入内容。
3. 在 config/metadata.tex 设置通用格式。将 config/local.example.tex 复制为 config/local.tex，真实个人资料只放本地覆盖文件。不要猜测学籍、作者译名或保密级别。模板中的专业硕士、公开和字体均为示例。
4. 四章骨架可自由扩展。新章使用独立 tex，在 main.tex 中按顺序引入。按模板版本核对摘要、关键词、图表索引、符号、缩略语、参考文献、附录、致谢和简介，避免重复生成。

## VS Code 与插件

保留模板中的 .vscode/extensions.json 和 settings.json。用户要求安装并打开时，先确认 code --version，在复制后的论文目录运行 Windows 的 open-vscode.cmd 或 macOS / Linux 的 sh ./open-vscode.sh。启动脚本检查 james-yu.latex-workshop，缺少时安装，随后打开目录和 main.tex。用 code --list-extensions 确认安装结果。只要求配置推荐时不执行安装。已有工程合并推荐和编译配方，保留其他插件、个人设置和已有文件。TeX 发行版需单独核对。

## 续写、审阅与绘图

按需读取 [写作命令与示例](docs/writing.md#writing)。在技能根目录运行 Python 脚本，工程和数据使用绝对路径。只在用户选定的独立工程操作。

- 续写时先运行 scripts/writing.py resume，结合当前源码和 Git 改动核实上次记录。记忆只作为参考，冲突以用户当前要求和实际材料为准。启用进度记录后，每次实质修改并检查完毕再执行 note --done 和 --next，注明已验证与未验证事项，不记录凭据、个人身份和未公开原始数据。只审阅时不写文件。
- 拟定大纲时先核实学位、研究方向、方法、现有证据及学院要求。为每章说明问题、证据、预期图表和缺口。根据研究实际用 outline --topic、--kind 及重复 --chapter 生成完整自定义章节列表。学术型关注理论与证据，专业型关注应用边界与验证，本科突出个人实现，博士逐项对应贡献和验证。仅在要求启用时运行 activate；已有改稿只提出逐章合并方案。
- 运行 scripts/preflight.py，按需追加 --language 或 --blind。逐项核实提示是否为注释、示例、宏展开或配置覆盖。审稿按文件行号、原句、问题、证据和修改建议输出。对照方法、图表与摘要核查变量、单位、数据、因果和对比基线。未提供来源则标为待核，保持数值、引用、结论强度和作者原意。只要求审查时不直接改稿。
- 需要科研图时使用 writing.py plot。按数据选择 line、bar、scatter，流程用 flow。先核对列名、单位、行序和缺失值。不得捏造或自行插值。用户要求插入时在正文加入对应 input、ref，确认标签唯一、题注正确，再编译检查图片与坐标轴。图源包含数据，未经授权不得公开。
- 版本比较用 history 和 diff。恢复章节先核对提交号和相对路径，再 recover 到 .thesis/recovered，报告新旧差异和副本位置，不覆盖当前文件。与用户确认前不把恢复稿合并回正文。

## 写作与校核

- 明确研究问题、前文输入、方法选择、可核验结果、限制与后续用途。依据用户真实研究类型安排章节，文献综述按问题组织。保留未完成部分，不自作主张进入后续章节。
- 区分引用、假设、推导、数据分析与实测。关键结论关联到原始页码、图表或可复现计算。说明参数来源、单位和假设，区分用于拟合与独立检验的证据。无实测值时标明待测，可给出方案和空白记录表。
- 引用核对原始作者、题目、年份及来源，维护 references/thesis.bib。保留必要的图源和改绘说明。替换示例引文、图表和公式。不要把示例结果写成研究发现。
- 使用 LaTeX 自动编号和交叉引用。图题在下，表题在上，标签置于题注之后。长标题可为索引提供短标题。更新符号和缩略语对照表。
- 从工程根目录执行 [命令行指南](docs/advanced.md#手动搭建)中的构建命令。排查首个错误，检查日志的未定义引用、缺字和越界。复看 PDF 的封面、目录、图表、公式及参考文献。给出修改位置、实际检查和未解决问题。仅审阅现有 PDF 时明确未重新构建。

## 公开边界

分享通用模板时从原始 assets/template 新建干净副本，不复制用户的论文仓库或提交历史。核对所有文件和隐藏项，排除身份资料、未发表内容、原始数据、编译记录、私有链接与本机路径。只在用户明确授权后执行发布。

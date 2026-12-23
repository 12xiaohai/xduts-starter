# 提交前检查与盲审

[返回首页](../README.md) · [提示词大全](prompts.md) · [常见问题](troubleshooting.md)

先按[正式稿和盲审稿的编译步骤](templates.md#degree-guide)生成对应文件。仅需环境体检时可直接从本页开始。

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

[查看 GitHub Actions](https://github.com/12xiaohai/xduts-starter/actions/workflows/compile.yml)。每次推送、拉取请求或手动触发后，TeX Live 分别编译本科、学硕、专硕、学博和专博的正式稿与盲审稿，并验证开题和中期样例。研究生阶段报告使用替代字体预览，本科中期是整理稿。测试检查 PDF 文件头、文献输出和编译日志。只使用仓库示例与虚构信息。打开对应运行的 Artifacts 下载样例和日志，保留 7 天。请按具体提交查看运行结果。云端 Linux 编译不能替代 Windows 安装验收、Zotero 实机同步或学院格式审核。

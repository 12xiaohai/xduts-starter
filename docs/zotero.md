# Zotero 文献管理

[返回首页](../README.md) · [提示词大全](prompts.md) · [常见问题](troubleshooting.md)

已有基础版可[补齐完整科研版](advanced.md#research)。浏览器负责收藏，Better BibTeX 导出条目，写入引用并重新编译后才能在论文中看到它。

<a id="connector"></a>

## 安装和验证 Zotero Connector

1. 完整版在 Windows 尝试识别默认浏览器并打开 [Chrome 商店](https://chromewebstore.google.com/detail/zotero-connector/ekhagklcjbdpajgpjgmbionohlpdbjgc) 或 [Edge 商店](https://microsoftedge.microsoft.com/addons/detail/nmhdhpibnnopknkmonacoephklnflpho)。其他情况打开 [Zotero 官方下载页](https://www.zotero.org/download/)，找到 Zotero Connector。Firefox 也从此处安装。Safari 用户安装 Zotero 后，在 Safari 设置的扩展面板中启用。
2. 在日常查文献的浏览器和用户配置中确认添加扩展。只想打开安装入口时运行 `python scripts/research.py --connector-only`。打开页面不代表已安装，脚本不会自动确认权限。
3. 保持 Zotero 桌面端运行，打开一篇论文的详情页，点击 Connector 图标，将文献保存到前面配置的分类。确认 Zotero 中出现该文献，再等待 `private/bbt.bib` 中出现对应引用键。
4. 在正文写入 `\cite{实际引用键}`，保存并重新编译，核对 PDF 的引用和参考文献。Connector 负责收藏，Better BibTeX 负责导出，添加文献不会自动改写正文。若收藏成功却没有导出，检查保存分类和 Better BibTeX 的 Automatic exports。

这些操作用 Python 3.9+ 标准库。基础搭建仍使用原脚本，不依赖 Python。以下从仓库根目录运行，按实际环境替换 python 或 python3 和工程路径。

## Zotero 与 Better BibTeX 自动同步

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

## 手动导入文献（与自动模式二选一）

1. 在西电工程中新建 private 目录。将 Zotero 中选定的分类导出为 UTF-8 BibTeX，保存到 private/zotero.bib。只导出文献条目，避免包含附件、本地路径与笔记。若使用 Better BibTeX，可把自动导出目标直接设为此文件。复制来的文件只代表复制时的版本。
2. 执行下面任一命令。sync 合并手写库和导出库，build 每次合并成功后再调用 latexmk。两份原文件均保留。

~~~sh
python scripts/thesis.py sync ../my-thesis
python scripts/thesis.py build ../my-thesis
~~~

3. 在正文使用导出的引用键，例如 `\cite{yourKey}`。在 build/main.blg 和 PDF 中检查结果。VS Code 默认保存编译使用上次合并结果，更新任一文献库后请重新运行 sync 或 build。

生成的 private/combined.bib 仅供编译，已忽略整个 private 目录。结构与字段检查范围见[文献校验](review.md#checks)。重复键或空导出会中止合并，请修复后重试。要停用时把 combined.bib 移出该路径，重新编译即可恢复手写库。旧版工程可将下行插入 config/metadata.tex 的 local.tex 加载语句之前。先检查本地配置没有覆盖 bib-resource。

~~~tex
\IfFileExists{private/combined.bib}{\xdusetup{info={bib-resource={private/combined.bib}}}}{}
~~~

## 同时管理本地版本和手动文献库

可以直接对 Codex 说

~~~text
使用 $xduts-starter 创建西电专业硕士论文工程。为我启用本地 Git 版本管理，
每次修改并验证成功后保存一个版本，不推送。我的 Zotero 文献已导出为
桌面的 group.bib，请复制到工程的 private/zotero.bib，合并后编译。
~~~

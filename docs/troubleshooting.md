# 安装与编译排错

[返回首页](../README.md) · [提示词大全](prompts.md)

[让 Codex 做只读体检](prompts.md#check) · [查看检查命令](review.md)

## 常见问题

- **找不到主文件**　确认打开的是复制出的论文目录，根目录中有 `main.tex`。
- **文献引用显示问号**　检查引用键与 `references/thesis.bib` 是否一致，查看 `build/main.blg` 后重新运行 latexmk。示例使用 BibTeX。
- **编译失败**　先看 `build/main.log` 中最早的错误。类文件版本不同时，用 `texdoc xduts` 核对选项及主文件中的兼容设置。
- **准备公开自己的工程**　检查暂存文件、提交历史和导出的 PDF。忽略规则无法撤回已经提交的个人信息。请勿上传未经授权的原始文献、实验数据或含身份信息的编译产物。

## 安装或同步卡住时

- **Codex 里找不到 Skill**　重启 Codex，按[手动安装](installation.md#skill-install)核对目录层级。
- **提示已有同名目录**　保留当前目录。已有论文按[继续写作](templates.md#existing)处理，单独演示用新的空闲路径。
- **缺字体或找不到 TeX 命令**　先检查[平台与字体](installation.md#platforms)，新安装后重启终端和 VS Code。
- **Zotero 已收藏但没有出现在 PDF**　按[收藏验收步骤](zotero.md#connector)依次检查分类、导出文件、实际引用键和编译日志。
- **完整科研版某一步失败**　在[原工程重试](advanced.md#research)，不用重新创建论文。
- **研究生开题或中期缺少指定字体**　先查看[阶段预览命令](stages.md#stages)，预览稿的分页可能变化。
- **需要恢复旧章节**　先按[版本管理指南](git.md#保存西电工程的本地版本)导出副本，再比较差异。

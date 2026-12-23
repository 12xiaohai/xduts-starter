# Git 本地版本管理

[返回首页](../README.md) · [提示词大全](prompts.md) · [常见问题](troubleshooting.md)

以下命令从 Skill 根目录运行，辅助脚本需要 Python 3.9+。将示例路径换成实际论文目录。

## 保存西电工程的本地版本

先安装 Git 并设置自己的提交身份。在新工程首次运行时自动初始化本地仓库，后续按需执行。只在执行命令时保存，不在后台监控。

~~~sh
python scripts/thesis.py snapshot ../my-thesis -m "完成绪论初稿"
git -C ../my-thesis log --oneline
git -C ../my-thesis show HEAD:chapters/introduction.tex
~~~

保存 main.tex、模板配置与启动文件、三个正文及前后置目录的 tex 文件、references/thesis.bib 和 figures 中常用图片及 tex 文件。排除 config/local.tex、config/shared.tex、private、build 和其他未列入的文件。正文、作者简介、插图本身也可能包含敏感资料，提交前请检查。已有暂存内容时停止，提交失败后检查 git status。不会创建远程仓库或上传。请另行备份私有文献、个人配置和原始数据，同盘历史无法防止磁盘损坏。

## 对比历史与恢复章节副本

需先有[本地快照](git.md#保存西电工程的本地版本)。先看 history，可用提交号替换 HEAD。下面比较最近一次提交与当前已跟踪文件，再导出该提交的 results.tex。

~~~sh
python scripts/writing.py history ../my-thesis
python scripts/writing.py diff ../my-thesis HEAD
python scripts/writing.py recover ../my-thesis HEAD chapters/results.tex
~~~

用 diff ../my-thesis 旧提交号 --to 新提交号比较两次提交。recover 支持 chapters、frontmatter、backmatter 中的 .tex 文件，副本写入 .thesis/recovered/提交号/原路径，已有副本和当前稿件均受保护。Git 无法找回从未提交的文件。

本地快照不包含 private/stages 中的阶段稿。单独备份这些材料和原始数据。导出到 chapters/reused 的素材可能进入下个版本，提交前先核对。

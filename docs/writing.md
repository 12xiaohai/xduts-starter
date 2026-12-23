# 论文写作与科研绘图

[返回首页](../README.md) · [提示词大全](prompts.md) · [常见问题](troubleshooting.md)

需要比较历史或恢复旧稿时，请看 [Git 版本管理](git.md)。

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

默认从 main.tex 跟踪常用的 input 和 include，--blind 从 blind.tex 起步。报告标明文件和行号。检查重复标签、未定义引用、空引用、文献键、缺失图片、图表题注和标签、疑似示例残留。错误返回 1，只有提示时返回 0。配置中的默认占位符可能已被本地值覆盖，复杂宏与自定义路径可能误报或漏报。最后请做[编译、日志和盲审 PDF 检查](review.md#checks)。

### 5. TikZ 流程图和 PGFPlots 数据图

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

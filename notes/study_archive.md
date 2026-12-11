# 历史学习打卡日志归档（冷数据）

> **说明**：为控制 [AI学习进度与跨会话交接.md](../AI学习进度与跨会话交接.md) 的上下文体积，超过 3 天的历史打卡日志按时间归档至此。**日常新开对话默认不读取本文件**，仅在需要回溯早期阶段细节时查阅。

---

### Day 0（2026-11-21｜规划定稿日）
- **已完成**：完成真实知识框架摸底；避让 11 月底考试、12/15 开题、春节与 2–5 月毕设；在 `C:\Users\ShuFen\学习初级数据` 搭建完成终版规划书、工作区自动规则与跨会话进度追踪系统。
- **下一步（Day 1）**：在 `C:\Users\ShuFen\学习初级数据` 下建 `src/`、`data/`、`out/`，攻克 Python 文件读写（`with open`）与 `pip install pandas matplotlib`。

### Day 1（2026-11-22｜阶段一）
- **今日学习内容**：大白话理解 `with open` 与 `pip`；看完黑马程序员《8天Python从入门到精通》第 8 章（文件操作）；搞懂"为何文件不能直接中间插队，任意位置插入需先 `readlines()` 读入列表 `insert` 再 `'w'` 写回"；完成 `pip install pandas matplotlib`。
- **实操产出**：
  - 建立目录 `data/`、`out/`、`src/` 与测试数据 `C:\Users\ShuFen\学习初级数据\data\numbers.txt`（7 个整数）、`data\drive_log.txt`（5 行日志）；
  - 亲手写出并跑通 `C:\Users\ShuFen\学习初级数据\src\calu.py`，生成 `C:\Users\ShuFen\学习初级数据\out\result.txt`（`平均值：12412.71`）；
  - 额外完成 3 道巩固练习：`src\practice1.py`（→ `out\summary.txt`）、`src\practice2.py`（中间插入+空行过滤+末尾补 `\n` 保护）、`src\practice3.py`（→ `out\big_numbers.txt`，过滤大于 50 的数并统计）；
  - 终端成功安装并导入验证 `pandas 3.1.1`、`matplotlib 3.11.2`（Python 3.13 环境）。
- **抽查与掌握度**：
  - 已掌握：`with open` 读写文件流程、`'w'` 覆盖与 `'a'` 追加区别、逐行 `.strip()` 清洗与 `int()` 转类型后用 `sum(numbers) / len(numbers)` 计算均值（收尾 2 道小测全对）。
  - 新暴露薄弱点：开局 `sum(a, b, c)` 传参误区；PowerShell 终端误输入 `exit()`；`calu.py` 缩进位置与空文件/小数容错待优化。
- **明日精确第一步**：开局抽查 Day 1 错题本 2 题 → 顺手精简 `src/calu.py`（把 `avg` 移出 `with` 块）→ 学黑马 Python 第 9 章（异常、模块与包），给 `calu.py` 加上异常兜底以冲刺完成 M1。

### Day 2（2026-11-22｜阶段一｜M1 通关）
- **今日学习内容**：看完黑马 Python 第 9 章（异常捕获 `try/except/else`、模块与包 `import`、`if __name__ == "__main__":`）。
- **实操产出**：
  - 升级 `C:\Users\ShuFen\学习初级数据\src\practice1.py`：用双层 `try/except/else` 兼容脏数据行（`ValueError`）、文件缺失（`Exception`）与空文件除零（`ZeroDivisionError`），验证 `'data/ABC.txt'` 与 `'data/numbers.txt'`（含 `abs` 与空行）均不崩溃，输出 `out\summary.txt`；
  - 拆分模块化工程：`C:\Users\ShuFen\学习初级数据\src\my_tools.py`（封装 `read_numbers(file_path)` 返回数字列表与 `calc_stats(numbers)` 返回统计字典 + 底部 `__main__` 自测）与 `C:\Users\ShuFen\学习初级数据\src\main.py`（导入并计算均值 `12412.71`，屏蔽模块测试输出）；
  - 额外完成 Day 2 巩固练习：`src\practice4.py`（多函数导入统计）、`src\practice5.py`（`safe_divide` 练 `ValueError`/`ZeroDivisionError`/`else`/`finally`）、`src\practice6.py`（脏数据行号记录 → `out\clean_result.txt` + `out\bad_rows.txt`）。
- **抽查与掌握度**：
  - 已掌握：`try/except/else` 执行时机、`if __name__ == "__main__":` 原理（收尾 2 题全对）；Day 1 错题本两项抽查通过（1/2）。
  - 新暴露薄弱点：写 `main.py` 时曾用 `list` 做变量名撞车内置函数，以及三元表达式配合 `:.2f` 对 `None` 格式化的坑（已现场改通）。
- **下一步精确起点**：进入 **M2（GeekHour 30 分钟 Linux 命令行 + 安装 Git + 盲敲 10 条命令）**。

### Day 3（2026-11-22｜阶段一｜M2 通关）
- **今日学习内容**：理解 Linux 命令行与工作目录/相对路径概念（`.`、`..`、`~`）；了解 Git Bash 与真 Linux 服务器的 80% 重合与 20% 差异；学习 GeekHour《30分钟Linux入门教程》及常见看日志命令（`head` / `tail` / `grep`）。
- **实操产出**：
  - 确认本机已安装 Git 2.54.0（`C:\Users\Git\cmd\git.exe`），并在 VS Code 成功切出 `Git Bash`（`$`）；
  - 在 `Git Bash` 完成 3 关全量实操：安全沙盒 `test_cli` 内跑通 `pwd / ls -la / mkdir / cd / touch / echo > / cat / cp / mv / rm -r / clear` 并清理干净；亲手复现并理解 `cd src` 后 `python main.py` 找不到 `data/numbers.txt` 的相对路径原理；实测 `head`、`tail`、`grep`。
- **抽查与掌握度**：
  - 已掌握：10 条核心命令行主干动作、相对路径与工作目录关系、`sum()` 命名避坑（第 2 次复核通过，已从错题本毕业）。
  - 暴露薄弱点：`>>>` 退出仍误答为 `exit`（重置待连续 2 天通过）；盲敲测试时曾出现 `echo` 方向写反、`echp"done"` 少空格与拼写错、`head - n` 多空格、漏 `.txt` 后缀及 `data/` 前缀（已现场纠偏）。
- **明日精确第一步**：进入 **M3（GeekHour 一小时 Git `BV1HM411377j` + 注册 GitHub + 完成 3 次 `commit` 并 `push`）**，并在开局先执行「Linux 高频命令 5 轮间隔强化计划」第 2 轮（+1 天）闭卷抽查。

### Day 4（2026-11-23｜阶段一｜M3 通关）
- **今日学习内容**：通过间隔记忆第 2 轮（+1 天）抽查；学习 Git 与 GitHub 核心概念与 `.gitignore` 忽略机制；看完 GeekHour《一小时Git教程》（`BV1HM411377j`）。
- **实操产出**：
  - 重新配置本地全局 Git 署名并对齐 GitHub 绑定邮箱（`lvjunhan` / `2983136618@qq.com`）与中文路径显示（`core.quotepath false`）；
  - 新建 `C:\Users\ShuFen\学习初级数据\.gitignore`（成功忽略 `__pycache__/`、`*.pyc`、`out/`）；
  - 本地完成 `git init` 及分模块 `commit`，修正远程仓库地址（`git remote set-url`）后 `push` 至 GitHub 公开仓库 `https://github.com/shufen12/data-career-prep`；
  - 掌握 VS Code 源代码管理图形界面（新增 `README.md` 并推云端），并独立完成 **M1–M3 三合一无提示综合检验《车速日志质检小工具》**：命令行造 `data/speed_log.txt`、`src/log_parser.py`、`src/run_check.py` → `out/speed_report.txt` + `out/speed_errors.txt`，提交 `5dc319e` 已同步 `origin/main`。
- **抽查与掌握度**：
  - 已掌握：Git 三区流转与 `add` / `commit` / `push` 区别、`.gitignore` 忽略机制（收尾 2 题全对）；间隔记忆第 2 轮完成（`echo` 方向、`-n 3`、`data/` 全对；仅遗留 `>` 覆盖 vs `>>` 追加区分，留 11-25 第 3 轮追查）；`>>>` 用 `exit()` 通过 1/2；独立跑通 Python 异常+模块化+命令行+Git 推送闭环（曾遇 `mkdir` 建文件误区与 `speed <= 0` 提前 `return` 误区，均已改通）。
- **明日精确第一步**：启动 **M4（市场校准日）**：调研 20 份上海/深圳真实 JD（10 份智驾/车企数据岗 + 10 份通用数据分析岗），汇总高频技能词；同时在 11-25 开局执行 Linux 命令行第 3 轮间隔抽查。

### Day 5（2026-11-24｜阶段一｜M4 通关）
- **今日学习内容**：通过 BOSS 直聘与牛客网一线检索完成真实招聘市场校准；学会甄别并排除"AI 算法岗、硬件射频测试、机械臂采集操作员、爬虫开发"4 类伪对口坑位，理清「数据可视化」在岗位中的真实考查方式。
- **实操产出**：
  - 整理并去重 11 份高质量真实 JD（A 组车企/智驾/车辆运营 4 份 + B 组通用/制造业/AI 数据运营 7 份）存入 `C:\Users\ShuFen\学习初级数据\notes\jd_research.md`；
  - 完成真实词频统计与校准结论：Python（82%）、SQL（73%）、BI 看板（45%）、AI 提效（36%）、Excel 透视/函数（27%，集中在 8–15K 入门岗），决定投递前预留 2 天补齐 Excel 透视/`XLOOKUP` + BI 看板。
- **抽查与掌握度**：
  - 已掌握：`>>>` 敲 `exit()` 与 `$` 敲 `exit` 连续 2 天通过（已从错题本毕业）；`>` 覆盖与 `>>` 追加区分答对。
  - 待复核：`git remote set-url origin 新地址` 曾遗忘，留下一轮抽查；11-25 起触发 Linux 高频命令第 3 轮（+3 天）场景串联闭卷测试。
- **明日精确第一步**：开局抽查 `git remote set-url`（若已到 `2026-11-25` 同步执行 Linux 第 3 轮场景闭卷测试）→ 3 句大白话理解 Pandas DataFrame/Series → 开启 **M5（蚂蚁学Python《Pandas数据分析从入门到实战》P1–P3）**。

### Day 6（2026-11-24｜阶段一｜M5 起步与课程校准）
- **今日学习内容**：
  - 3 句大白话吃透 `DataFrame`、`Series` 与 `Jupyter Notebook` 定位，核实 VS Code Python 解释器路径（`Python315\python.exe` 已装 `pandas 3.1.1`、`ipykernel 7.4.0`）；
  - 看完原定蚂蚁学Python P1–P3 后因节奏跳跃、缺过渡与环境割裂，经 `/grill-me` 拆解将 M5 主教程统一切换为 **尚硅谷《Python数据分析》第 022–052 集（Pandas）+ 第 053–060 集（Matplotlib）**（跳过 001–021 装软件与 NumPy，遇零星 `np.` 现查），并改用 VS Code 安装 `Jupyter` 插件跟练。
- **实操产出**：
  - 独立编写并跑通 `C:\Users\ShuFen\学习初级数据\src\day6_pandas_intro.py`：
    - 读入 `data/cars_sample.csv` 并识别 `mileage_km` 缺失值（`7 non-null`）；
    - 修正 `read_csv` 与 `to_csv` 混淆，用 `sep='\t', header=None, names=[...]` 读入无表头 `data/sensor_log.txt`；
    - 验证单列 `Series`（均价 `18.97`）与双列列表包裹 `df[['price_wan', 'brand']]` 返回 `DataFrame` 的差异。
  - 在 VS Code 安装微软官方 `Jupyter` 插件，并新建 `src/test_nb.ipynb` 结合 `os.getcwd()` 自行修正相对路径 `../data/cars_sample.csv` 成功渲染出交互表格。
  - 已同步更新 `转行AI数据岗-零基础重构规划书.md` 与交接单中的 M5 课程方案。
- **抽查与掌握度**：
  - 已掌握：避免变量名覆盖内置名（`str` 避坑原理 Day 6 答对）；`read_csv` 参数分工、`df[[]]` 双层方括号原理与 `.ipynb` 相对路径定位。
  - 待复核：`git remote set-url origin 新地址` 连续两次未写出（已附常用 Git 速查表，Day 7 继续巩固）；11-25 触发 Linux 高频命令第 3 轮（+3 天）场景串联闭卷考。
- **明日精确第一步**：开局执行 **Linux 第 3 轮（11-25）场景串联闭卷测试** + 复核 `git remote set-url` → 直接开看 **尚硅谷《Python数据分析》第 022–027 集（Pandas 概述与 Series）**（VS Code Jupyter 环境已就绪）。

### Day 7（2026-11-25｜阶段一｜M5 `Series` 全章通关 + 1小时综合巩固）
- **今日学习内容**：
  - 彻底弄懂 `pd.read_csv` 中 `sep='\t'`、`header=None` vs `header=0` 与 `names=[...]` 潜规则，并在实测中验证了误用 `header=0` 静默丢第 1 行数据的风险；
  - 完成 **尚硅谷《Python数据分析》第 022–033 集**（`Series` 全部核心知识：自定义索引 `index`、`loc`/`iloc`/`at`/`iat` 切片左闭右开差异、常用统计/排序/去重方法、`np.random.seed`/`randint`、滑动窗口 `rolling`、重采样 `resample` 及 5 个业务案例）。
- **实操产出**：
  - 完成 **Linux 高频命令第 3 轮（11-25）场景串联闭卷考**（在 VS Code Git Bash 实操建目录、写/追加、查内容、删目录全跑通）；
  - 编写并跑通 `C:\Users\ShuFen\学习初级数据\src\day7_series.ipynb`（含全部 `Series` 笔记、5 个视频案例、自主完成电动车续航 `range_km` 筛选降序、`loc` vs `iloc` 对比验证）；
  - 完成 **Day 1–Day 7 一小时三关综合巩固**：
    - 第 1 关：Git Bash 造出 `C:\Users\ShuFen\学习初级数据\data\review_raw.txt`（含故意脏数据）并实操 `cp` / `head -n 2` / `grep` / `mv` / `rm`；
    - 第 2 关：编写并跑通 `C:\Users\ShuFen\学习初级数据\src\review_day7.py`（`with open` + `try/except ValueError` 跳过第 3 行脏数据 `bad_km`，算出 3 辆有效车平均里程 `20666.67`）；
    - 第 3 关：在 `src\day7_series.ipynb` 串联读入 `../data/review_raw.txt`（`header=None` 保住 `BYD`）、品牌索引 `Series` 筛选排序（`Tesla 23.19`、`Geely 14.77`）与 `rolling(2).sum() == 2` 车速滑动窗口（`['f3', 'f6']`）；
  - 完成 `git remote -v` 核验并提交推送至 GitHub `origin/main`（commit `Day7: 复习并跑通Series案例与...`）。
- **抽查与掌握度**：
  - 已掌握：`git remote set-url` 答对（1/2）；`header=None` vs `header=0` 答对（1/2）；`loc`（全闭）vs `iloc`（左闭右开）原理、`rolling(2).sum() == 2`、双层 `Series` 条件筛选 `&` 与 `ascending=False` 降序。
  - 新暴露/待复核：
    1. Linux 第 3 轮暴露 `echo`、`head`、`grep` 一度遗忘及“复制”误用 `clone`/`mv` 而非 `cp`，留待 **11-29 第 4 轮**必考；
    2. 复习写 `review_day7.py` 时曾把空列表 `[]` 错放进 `for` 循环内（已现场自行定位修好），并暴露 `if line.strip():` 不会原地剥掉 `line` 末尾 `\n` 的误区（已用 `line.strip().split(',')` 改通）；
    3. `day7_series.ipynb` 复习中曾把 `read_csv` 误写成 `read_txt`、`names` 少 `s`、以及混淆 `index=` 与 `name=`，经引导均已当场独立改通。
- **明日精确第一步**：开局 2 分钟抽查 **`header=`/`names=` 配合** + **`git remote set-url` 终检** + **`.strip()` 返回值原理** → 3 句大白话吃透 `DataFrame` 行列结构与索引 → 开看 **尚硅谷《Python数据分析》第 034–038 集（`DataFrame` 创建、属性与索引操作）**。


### Day 8（2026-11-26｜阶段一｜M5 `DataFrame` 核心 034–042 + 方法论沉淀）
- **今日学习内容**：
  - 复盘并修正 `header=None, names=[...]`、`line.strip().split(',')` 及 `git remote set-url` 原理（明确日常提交可用 VS Code 图形界面，低频维修命令懂原理备查即可）；
  - 完成 **尚硅谷《Python数据分析》第 034–042 集**（`DataFrame` 4 种创建方式、常用属性 `shape`/`columns`/`dtypes`/`T`、`loc`/`iloc`/`at`/`iat` 二维行列切片、多条件 `&`/`~` 布尔筛选、`isin`/`isna`/`notna`/`sort_values`/`nlargest`/`describe`/`drop`/`rename`/`reset_index(drop=True)`/`nunique`/`drop_duplicates`）；
  - 通过 `/grill-me` + `/learn /plan` 定稿**「三类分级出题协议」**（写入本文件第 0 节），并沉淀为跨领域通用全局技能 `study-coach`。
- **实操产出**：
  - 编写并跑通 `C:\Users\ShuFen\学习初级数据\src\day8_dataframe.ipynb`（4 种 `DataFrame` 创建、`cars_sample.csv` 前两关二维切片与筛选统计、新协议第 1+2 类应用题与 `drop`/`rename`/`reset_index(drop=True)`/`drop_duplicates` 补充加练）；
  - 创建全局技能 `C:\Users\ShuFen\.gemini\config\skills\study-coach\SKILL.md` 及通用模板 `resources\handoff-template.md`。
- **抽查与掌握度**：
  - 已掌握：`loc[行切片, [列名列表]]` vs `iloc[行切片, [整数列位置列表]]` 二维对齐切片；`~列.isna()` 与 `isin` 联合过滤 `NaN`；链式 `( ... ).round(2)`；`cars['city'].drop_duplicates()`（`Series`）vs `cars.drop_duplicates(subset=['city'])`（`DataFrame`）类型与数据差异。
  - 新暴露/待复核：`header=None, names=[...]`（曾误答 `head=0, name=...`）、`strip()` 括号、`NaN` 不可用 `!= None`、拼写 `sort_values`/`DataFrame`、`reset_index(drop=True)` 需接住返回值，以及 `describe()` 需结合 `min`/`max`/`std` 判断离散度。
- **明日精确第一步**：开局 2 分钟抽查 **`header=None` vs `header=0`**、**`NaN` 判空与 `reset_index(drop=True)` 原理**、**`describe()` 离散度视角** → 3 句大白话前置建模 → 开看 **尚硅谷《Python数据分析》第 043 集起（`DataFrame` 进阶清洗与分组聚合，至 052 集收尾后触发第 3 类真实工作流综合题）**。

### Day 9（2026-11-27｜阶段一｜M5 `Series` & `DataFrame` 022–042 巩固专场）
- **今日学习内容**：
  - 不推进新视频，专注梳理 `Series` 与 `DataFrame`（022–042 集）核心差异与 5 大高频雷区图谱，按 `study-coach`「三类分级出题协议」完成全套 3 关巩固；
  - 吃透 Pandas 3.1.x 中 `inplace=True` 弃用警告（统一改用赋值接返回值）、`DataFrame.nlargest` vs `Series.nlargest` 差异、布尔 `Series` 的 `.any()`/`.all()` 聚合逻辑及 `df.loc[布尔Series, 列名]` 索引对齐筛选原理，并理清 PyCharm 运行配置工作目录与 Git Bash 根目录相对路径差异。
- **实操产出**：
  - **第一套（第 1 类闭卷排雷）**：完成 4 题闭卷问答，巩固 `header=None`（纠正 `hearer` 拼写）、`~isna()` 过滤、`sort_values`/`reset_index(drop=True)` 接返回值、`iloc` 整数左闭右开与 `.strip()` 返回值原理；
  - **第二套（第 2 类智驾路测筛选）**：编写并跑通 `C:\Users\ShuFen\学习初级数据\src\day9_review.ipynb`（自造含 `np.nan` 与重复行的 7 条路测记录，完成 `drop`、`rename`、`drop_duplicates`、`~isna()`、`isin`+`&` 筛选、`nlargest(2, 'takeover_cnt')[['seg_id', 'takeover_cnt']]` 与 `describe()`）；
  - **第三套（第 3 类工作流综合）**：编写并在 Git Bash 根目录跑通 `C:\Users\ShuFen\学习初级数据\src\review_day9.py`（封装 `analyze_sensor_log(file_path)` 含 `try/except FileNotFoundError`、`pd.read_csv(..., sep='\t', header=None, names=...)`、晴天超速筛选、`rolling(2).sum() == 2` + `.any()` + `df.loc[hit, 'frame_id']`，真路径 `data/sensor_log.txt` 与假路径 `data/missing.txt` 双调用均通过，并运行 `git status` 核验变更）。
- **抽查与掌握度**：
  - 已稳固/毕业：`.strip()` 字符串不可变性与调用括号（连续 2 天通过，正式从错题本毕业）；`~isna()` 判空、`reset_index(drop=True)` 接返回值、`iloc` 整数左闭右开、`loc[布尔Series, 列]` 与 `.any()` 原理。
  - 待复核：`header=None` + `sep='\t'`（通过 1/2，Day 10 终检）；`describe()` 离散度须拆看极差 `max - min` 与 `std` 相对 `mean` 波动（纠偏“极值与标准差差值”表述）；`nlargest` 与 `sort_values` 主次列顺序；**11-29 触发 Linux 第 4 轮间隔测试**。
- **明日精确第一步**：开局 2 分钟抽查 **`header=None` + `sep='\t'`（终检）**、**`describe()` 极差与 `std` 口径**、**`df.loc[布尔Series, 列]` 与 `nlargest`** → 3 句大白话前置建模 → 开看 **尚硅谷《Python数据分析》第 043 集起（`DataFrame` 进阶清洗与分组聚合，至 052 集收尾后触发阶段综合）**，并启动每日 **20–30 分钟 A 组微步防卡壳加练（按第 0 节第 8 条执行）**。

### Day 10（2026-11-29｜阶段一｜Linux 第 4 轮 + A 组三套微步业务特训）
- **今日学习内容**：
  - 按 `2026-11-29` 到期计划执行 **Linux 高频命令第 4 轮（+7 天）Git Bash 终端实操混考**，并掌握终端 `Tab` 键路径自动补全；
  - 彻底吃透 `pd.read_csv(..., sep=...)` 按指定分隔符切列的原理（`|` vs `;` vs `\t`）、`header=0` 替换旧表头 vs `header=None` 无表头区别，以及 `describe()` 中 `std` 占 `mean` 比例配合极差 `max - min` 判读离散度的正确口径（不再与均值做减法）；
  - 晚间补全 `.any()`（安检：≥1 个 `True`）vs `.all()`（全勤：全员 `True`）及 `df.isna().any().any()` 双重聚合逻辑，确立零英文门槛的“抄列名+8词前后缀+拼音兜底”3 招变量命名规则，并定稿打卡后《当日复盘表》同步至 `study-coach` 与 `ai-study-tracker` 技能。
- **实操产出**：
  - **Linux 第 4 轮实操**：在 Git Bash 跑通 `cp`（提示后）、`echo >>`、`head -n 2`、`grep`（提示后）、`mv`、`rm`、`cd`/`cd ..`、`python src/review_day9.py` 与 `git status`；
  - **A 组微步第 1 套（智驾 NOA 仿真回灌日报）**：新建 `data/sim_eval_log.txt` 并独立跑通 `C:\Users\ShuFen\学习初级数据\src\day10_drill.py`（`sep='|'`、`header=None`、去重去空、`isin`+`&` 筛 `min_ttc < 1.0` 高危接管、`sort_values`+`reset_index(drop=True)`、`nlargest(2, 'speed')`）；
  - **A 组微步第 2 套（车联网车队故障告警周报）**：新建 `data/fleet_fault_log.txt` 并独立跑通 `C:\Users\ShuFen\学习初级数据\src\day10_drill_2.py`（`header=0` 替换中文旧表头、`sep=';'`、`drop`+`~isna()`+`drop_duplicates()`、`isin`+`&`、`sort_values` 降序+`reset_index(drop=True)`、`nlargest`、`nunique()` 与 `describe()`）；
  - **A 组微步第 3 套（实车传感器连续帧质检）**：编写并跑通 `C:\Users\ShuFen\学习初级数据\src\day10_drill_3.py`（自定义 `index='f1'..'f6'`、`dtypes`、`rename`、`df.isna().any().any()`、`loc`/`iloc`/`at`/`iat` 对比切片、新增 `recall_rate` 列 + `.round(2)`、`.all()`、`rolling(3).mean().round(2)` 与 `.T` 转置）。
- **抽查与掌握度**：
  - 已稳固/毕业：`header=None` vs `header=0` 与 `names=`/`sep=` 配合（连续 2 天实操过关，正式毕业）；`~isna()`、`nlargest(2, '数值列')[展示列]`、`loc`/`iloc`/`at`/`iat` 切片、`.round(2)`、`rolling(3).mean()`、`echo >>`、`head -n`、`mv`、`rm`；`describe()` 标准差占均值比例 + 极差口径答对（1/2）。
  - 待复核/未通过项：Linux 无提示下遗忘 **`cp`** 与 **`grep`**（Day 11 开局追查）；`df[...]` 多条件/布尔筛选外层括号（第 2、3 套均有漏套 `df[...]` 复发）、`.sum()` 括号、`sort_values`（非 `sort_index`）及赋值接返回值；`.any()`/`.all()` 与有意义变量命名习惯（避免 `a`/`b`）。
- **明日精确第一步**：开局 2 分钟追查 **`cp`、`grep`** + 抽查 **`df[...]` 过滤外层括号、`sort_values` 接返回值、`.any()`/`.all()` 与 `describe()` 口径（终检）** → 3 句大白话前置建模 → 开看 **尚硅谷《Python数据分析》第 043 集起（`DataFrame` 进阶清洗与分组聚合，至 052 集收尾）** + 每日 20–30 分钟 A 组微步业务练手。


### Day 11（2026-11-30｜阶段一｜M5 进阶清洗与变形 043–046 + 方法与排期升级）
- **今日学习内容**：
  - 完成 **尚硅谷《Python数据分析》第 043–046 集**（多格式文件读写与 `index=False`/`encoding='utf-8-sig'` 防坑、缺失值删填 `dropna`/`fillna`/Pandas 3.x 新写法 `.ffill()`/`.bfill()`、重复值 `duplicated`/`drop_duplicates(subset=..., keep='last')`、安全类型转换 `pd.to_numeric(..., errors='coerce')`/`pd.to_datetime()`，以及宽长表变形 `pivot_table`/`melt`/`explode`），并沉淀至 [notes/cheatsheet.md](notes/cheatsheet.md) 第 4 节；
  - 对照 GitHub 5 个高星学习方法仓库完成方法论体检与升级（引入脚手架分级撤除/每周无拆解黑盒挑战、记忆二分+跨周复测、3 秒类型口述、脚本 `assert`+3 句业务结论、75% 推进线与双周外部校准），同步更新规划书、交接单、`GEMINI.md` 及 `ai-study-tracker` / `study-coach` 技能；并针对 12/10 开题答辩、12/16 结课论文与 3–5 天突发停学微调 12 月–1 月排期（留出 5 天机动缓冲）。
- **实操产出**：
  - 编写并跑通 `C:\Users\ShuFen\学习初级数据\src\day11_clean.py`（→ `out/day11_clean_frames.csv`）、`src\day11_drill.py`（→ `out/day11_fleet_clean.csv`）与端到端清洗管线 `src\day11_pipeline.py`（读 `data/road_test_raw.txt` + 缺失路径兜底 → 导出 `out/day11_road_clean.csv` 与 `out/day11_high_risk.csv`）；并用 `cp` 备份出 `data/road_test_backup.txt`；
  - **完成第 1 次 30 分钟无拆解黑盒挑战**（[src/blackbox1_adas.py](src/blackbox1_adas.py)，240 行真实感脏数据 `data/blackbox1_adas_log.csv` → `240→225→208` 干净行与 `32` 条 NOA 高危帧，零 Warning、3 条 `assert` 静默通过、导出 `out/blackbox1_clean.csv` 与 `out/blackbox1_high_risk.csv`）。
- **抽查与掌握度**：
  - 实操通过（1/2，待 Day 12 终检进跨周表）：`df[...]` 多条件外层括号、`isin([...])`、`sort_values`/`reset_index(drop=True)` 接返回值、`.any()`/`.all()` + `df.loc[布尔, 列]`、`to_numeric(errors='coerce')`、`ffill()`、`pivot_table`、`to_csv(..., index=False, encoding='utf-8-sig')`。
  - 待复核/新暴露习惯点：Linux `cp`/`grep` 与 `describe()` 口径尚未做闭卷终检（留 Day 12 开局必查）；`day11_pipeline.py` 尚缺 `assert` 硬校验、规范 `return` 与 3 句业务结论，且在 `dropna(subset=['min_ttc'])` 之前算了 `speed` 均值（轻微清洗顺序误差），变量 `dg_df` 缩写偏模糊。
- **明日精确第一步**：开局 2 分钟闭卷终检 **`cp`、`grep`** + **`describe()` 离散度口径与跨周表待终检项** → 3 句大白话前置建模 → 推进 **尚硅谷第 047–052 集（`groupby` 分组聚合与多表 `merge/concat`，目标 12/03 前看完）** + 当日微步（脚本末尾带 `assert` + 3 句业务结论）。

### Day 12（2026-12-02｜阶段一｜M5 Pandas 047–052 收官 + `concat`/`merge` 补齐 + 黑盒第 2 战）
- **今日学习内容**：
  - 完成 **尚硅谷《Python数据分析》第 047–052 集**（`pd.cut` / `pd.qcut` 数据分箱、`pd.to_datetime` & `.dt` 时间提取与 `resample`、`groupby` 多指标命名聚合）；发现该集未覆盖多表合并后，由 AI 现场大白话补齐 **`pd.concat` 与 `pd.merge`**（`left_on`/`right_on`、`inner` vs `left`、防行暴涨原理）；
  - 确立并固化 **“练前先更新 `cheatsheet.md`”** 习惯至 [GEMINI.md](GEMINI.md)、本交接单及全球通用技能 `study-coach` / `ai-study-tracker`；同步在 [notes/cheatsheet.md](notes/cheatsheet.md) 新增第 6 节（分箱/时间/分组/合并）与第 7 节（智驾评测业务指标白话字典：`接管率`、`min_ttc`、`AEB`）。
- **实操产出**：
  - **A 组微步（分箱+时间+`groupby`）**：`C:\Users\ShuFen\学习初级数据\src\day12_groupby.py`（读 `data/day12_takeover_log.csv` 60 行，按天气×车速分箱聚合接管次数与平均 TTC，完成 `assert` + 3 句量化业务结论）；
  - **A 组双表微步（`concat`+`merge`）**：`C:\Users\ShuFen\学习初级数据\src\day12_merge.py`（拼接 `day12_frames_p1/p2.csv` + 左连接 `day12_car_meta.csv`，验证 `inner` 丢行 vs `left` 保主表、`fillna('未知')`、`assert` + 结论）；
  - **B 组收官综合题（车企二手车两城周报）**：`C:\Users\ShuFen\学习初级数据\src\day12_cars_report.py`（拼接沪深 25 行表 → 去重去 `'err'` 保住 `0` 公里新车 `23` 行 → 按 `model_code` 去重维表后左连接 → 里程分箱+`.dt.day_of_week` 周末对比 + 3 条 `assert` + 量化结论）；
  - **第 2 次 45 分钟无拆解黑盒挑战**：`C:\Users\ShuFen\学习初级数据\src\blackbox2_fleet.py`（处理 316 行双月智驾脏 CSV `blackbox2_oct/nov.csv` + `blackbox2_car_meta.csv` → 排掉 `car_id` 大小写空格、负数/`>150` 速度、负 TTC、非法日期、维表重复 → 3 条 `assert` 卡门导出 `out/blackbox2_clean.csv` 304 行 → 定位 `HW2.0 高速` 56% 接管率及 10→11 月接管率从 23% 降至 14% 趋势）。
- **抽查与掌握度**：
  - 已稳固/过关：Linux `cp` & `grep`（闭卷通过，待 12-06 第 5 轮毕业考）；`df[...]` 外层套壳；`describe()` `std/mean` 核心口径；`pd.to_numeric(..., errors='coerce')` 与先去异常再填均值顺序（黑盒用 `.where()` 一次写对）；`concat`/`merge`/`groupby` 核心写法。
  - 待复核/新暴露习惯点：早间闭卷曾短暂复发 `sort_values` 漏赋值、`isin` 未用与 `.any()`/`.all()` 混淆（虽在日间 4 份脚本均实操写对，留 Day 13 开局 2 分钟闭卷终检）；实操新暴露 `pd.cut(..., include_lowest=True)`（`> 0` 误杀 `0` 公里新车）、单列 `.dropna()` 删不掉整行、`merge` 前须先对字符串主键 `.str.strip().str.upper()`、维表按主键去重、`assert` 放 `to_csv` 前及看表写结论防漏看单行（`HW3.0 高速` 32%）。
- **明日精确第一步**：开局 2 分钟闭卷终检 **`.any()` vs `.all()`、`sort_values(...).reset_index(drop=True)` 接返回值、`isin` 写法** + 抽检 **`pd.cut(..., include_lowest=True)`、`merge` 防暴涨与 `.str.strip().str.upper()`** → 3 句大白话前置建模 → 开看 **尚硅谷 Matplotlib 第 053–060 集**（学完先追加 `cheatsheet.md` 再敲画图微步，目标 `12/05` 前清空全部新视频）。

### Day 13（2026-12-03｜阶段一｜M5 Matplotlib 053–056 起步与 3 张智驾图表落盘）
- **今日学习内容**：
  - 完成开局 2 分钟闭卷终检（`isin`、`sort_values(...).reset_index(drop=True)` 接返回值、`.any()`/`.all()` 与 `pd.cut`/`merge` 防暴涨口答），纠偏后全部入跨周回测；
  - 用 3 句大白话前置建模 Matplotlib，观看 **尚硅谷《Python数据分析》第 053–056 集**（折线图 `plot`、竖向柱状图 `bar`、横向条形图 `barh`、饼图 `pie` 及中文乱码/负号方块修复）；
  - 练前将 Matplotlib 第 8 节模板写入并后续扩写为完整详版至 [notes/cheatsheet.md](notes/cheatsheet.md)（含画布 4 步生命周期、4 种图逐参数模板与 5 条避坑检查表）。
- **实操产出**：
  - 完成第 1 类选图判断（3/3 对）与闭卷排雷（纠偏 `pyplot` 是画图工具箱而非折线图、`barh` 用 `height=` 与 `savefig` 先于 `show`）；
  - 编写并跑通 `C:\Users\ShuFen\学习初级数据\src\day13_charts.py`（基于 `out/blackbox2_clean.csv` 304 行，零报错生成 3 张高清图：`out/day13_hour_trend.png` 时段接管率折线图、`out/day13_brand_rate.png` 品牌接管率横向条形图、`out/day13_hw_pie.png` 硬件版本样本占比饼图），并通过 `assert len == 304` 与 `os.path.exists` 校验。
- **抽查与掌握度**：
  - 已稳固/过关：`isin`、`sort_values` 接返回值与 `.any()`/`.all()` 终检入跨周（`12-06`）；`pd.cut(..., include_lowest=True)` 与 `merge` 防暴涨入跨周（`12-09`）；`groupby(..., as_index=False)`、`barh` 升序排列、`plt.xticks` 整点刻度与 `bar_label`。
  - 待复核/新暴露习惯点：`plt.pie` 初轮直接传入文本列触发 `TypeError`（按一轮阻力提示自行用 `groupby` 改通）、`labels=` 硬编码与 `Series` 静态红线（改用 `.tolist()` 消除）；开局闭卷曾短暂出现 `.sum().any()` 与 `df_clean['weather'] = df_clean[...]` 误写（已当场纠偏）；`src/day13_charts.py` 末尾尚待补 **3 句带数字业务结论注释**。
- **明日精确第一步**：开局 2 分钟闭卷抽查 **Matplotlib 4 步生命周期、`plt.barh(..., height=)` + `ascending=True`、`plt.pie` 先聚合传数字 + `.tolist()`** → 顺手补齐 `src/day13_charts.py` 末尾 **3 句业务结论注释** → 3 句大白话前置建模 → 看完 **尚硅谷 Matplotlib 第 057–060 集**（散点图/箱线图/子图与案例，抢在 `12/05` 前清空全部新视频）→ 先更新 `notes/cheatsheet.md` 再敲画图微步。

### Day 14（2026-12-04｜阶段一｜M5 Matplotlib 057–060 提前收官与多子图看板实战）
- **今日学习内容**：
  - 完成开局闭卷抽查（答对 Matplotlib 4 步生命周期与 `savefig` 先于 `show`、`pie` 先聚合传数字；纠偏 `['HW2.0', 'HW3.0']` 已是列表无需 `.tolist()`、`height=` 拼写与 `ascending=True` 为“升序”），为 [src/day13_charts.py](src/day13_charts.py) 折线图加上 `zip`+`plt.text` 白底标数字并补齐末尾 3 句量化业务结论注释；
  - 用 3 句大白话前置建模后，提前 1 天看完 **尚硅谷《Python数据分析》第 057–060 集**（散点图 `scatter`、箱线图 `boxplot`、直方图 `hist` 与多子图 `subplots`），**抢在 `12/05` 死线前清空阶段一全部新视频**；
  - 将折线图逐点标数字模板及 057–060 集全部新图表按业务用途归类合并进 [notes/cheatsheet.md](notes/cheatsheet.md) 第 8 节（含本机 Matplotlib `3.11.2` `boxplot` 必用 `tick_labels=` 提示与 7 条实战避坑检查表）。
- **实操产出**：
  - 编写并跑通 [src/day14_charts2.py](src/day14_charts2.py)（基于 `out/blackbox2_clean.csv` 304 行，`assert len == 304` 与 `os.path.exists` 校验零报错零警告通过），自动生成 2 张图：`out/day14_adas_dashboard.png`（1 行 3 列拼版看板：车速直方图 + 接管/未接管散点图 + `min_ttc` 箱线图）与 `out/day14_hw_boxplot.png`（4 组硬件版本 `min_ttc` 箱线图），并修复 `'mean'`/`'median'` 口径跑出真实中位数（`HW2.0=1.88s`、`HW3.0=2.83s`、`HW4.0=2.72s`、`未知=3.20s`）；
  - **晚间画图针对性加练**：完成 4 行闭卷拼写盲写，并用全新数据集 [out/blackbox1_clean.csv](out/blackbox1_clean.csv)（208 行）编写跑通 [src/day14_drill_charts.py](src/day14_drill_charts.py)，生成 2×2 四宫格智驾传感器看板 `out/day14_drill_board.png`（`barh` AEB 触发率排名 + `pie` 天气分布 + 分组 `scatter` + `cam`/`lidar` `min_ttc` 箱线图），零警告通过 `assert` 与中位数核对（`NIO=12.5%`、`晴天=37.5%`、`cam=1.94s` vs `lidar=2.95s`）。
- **抽查与掌握度**：
  - 已稳固/过关：3 秒类型口述（`g1` 为 `Series`）、`hist` 与 `boxplot` 选图判断、`plt.subplots` 拆包与 `axes[r, c].set_title`/`set_xlabel`/`set_ylabel`/`set_xlim`/`bar_label`/`legend`、`boxplot` 传原始分组序列列表与 `'median'` 口径。
  - 待复核/新暴露习惯点：晚间加练再次抓出 3 处细节隐患（均已当场改通）——闭卷写 `tick_label` 漏 `s`（应为 `tick_labels=`）与未拼全 `ascending=`/`height=`、2×2 子图里误调全局 `plt.xlim`/`plt.bar_label`/`plt.axis('equal')` 串格挤扁右下角箱线图、以及 `summary1.sort_values(...)` 删掉 `inplace=True` 后短暂漏写左值赋值（碰巧被字母序掩盖）；另 `src/day14_charts2.py` 第 72–73 行注释待随手改 `min_ttc` 与 `1.88s`。
- **明日精确第一步**：开局 2 分钟终检 **`plt.barh(..., height=)` + `ascending=True`（升序）**，并抽检 **`subplots` 子图 `set_`/`.legend()`/`set_xlim`、`boxplot` 传原始分组序列 + `tick_labels=`、`sort_values` 接返回值与 `'median'` vs `'mean'`** → 改好 [src/day14_charts2.py](src/day14_charts2.py) 第 72–73 行 `min_ttc` 与 `1.88s` 并把近期代码 `git push` 上 GitHub → 备好 M5 结项公开汽车/二手车 CSV（为 `12/06` Linux 第 5 轮毕业考 + Pandas 首批 `+7` 天回测热身）。

### Day 15（2026-12-05｜阶段一｜M5 扫尾推送 + 公开二手车黑盒第 3 战）
- **今日学习内容**：
  - 完成开局 2 分钟闭卷复核（一次写对 `summary = summary.sort_values('rate', ascending=True)` 与 `ax.barh(..., height=0.6)` 通过终检进 `12-10` 跨周回测；答对 `axes[i,j]` 与 `tick_labels=`，补齐子图 `set_` 前缀与 `boxplot` 传原始分组数值序列列表原理）；
  - 搞懂无唯一主键表如何通过先 `drop(columns=['Unnamed: 0'])` 再 `df.drop_duplicates()` 去重、`duplicated().sum() == 0` 校验、`df.info()` 已全是数字列时跳过 `pd.to_numeric`、`'count'` 不跳过重复数字（区别于 `'nunique'`）、`pd.cut(..., float('inf'), include_lowest=True)` 与 `pd.set_option` 防列折叠/千分位 `'{:,.2f}'`（并已补记进 [notes/cheatsheet.md](notes/cheatsheet.md) 第 5 节）。
- **实操产出**：
  - 改完 [src/day14_charts2.py](src/day14_charts2.py#L72-L73) 末尾 `min_ttc` 与 `1.88s` 注释；选定并下载 GitHub 公开 1.5 万行二手车数据集 [data/cardekho_used_cars.csv](data/cardekho_used_cars.csv)（15,411 行、14 列）；
  - **独立完成第 3 次 30 分钟无拆解黑盒挑战**：编写并跑通 [src/blackbox3_cars.py](src/blackbox3_cars.py)（删 `Unnamed: 0` → 去重 `167` 条 `15411→15244` → 保住 `0` 年新车并踢掉 `km_driven > 600000`/`seats < 2` 得 `15233` 行 → 2 条 `assert` 卡门导出 `out/car_clean.csv` → 完成 Top 5 品牌、手动 vs 自动挡均值/中位数对比、车龄分箱聚合与 3 句带数字结论）；
  - 完成本地 Git 提交（commit `49f2b1a day15:：继续黑盒挑战`）。
- **抽查与掌握度**：
  - 已稳固/过关：`barh` 用 `height=` + `ascending=True`（终检过关入跨周）；`df.drop(columns=...)` + `drop_duplicates()`；`pd.cut(..., float('inf'), include_lowest=True)` 与 `observed=False`；`groupby` 命名聚合 `'count'`/`'median'`/`'mean'`；保住 `0` 年边界不误杀。
  - 待复核/新暴露习惯点：黑盒初稿暴露 4 处细节——`nlargest` 误传 `str` 列且看串 `seller_type`、`assert` 中把 `duplicated()` 误写为 `drop_duplicates()`、结论读七位数大数字时少看一个 `0`（`105万 vs 50万` 初看成 `十万/五万`，已自行改准为 `一百万/五十五万`）、以及 `brand_top5` 初漏 `print` 并在第 70 行留有 `Mashindra` 拼写小手误；`subplots` `set_` 前缀与 `boxplot` 传原始序列留 Day 16 终确认。
- **明日精确第一步**：（已按 12/05 开题通关微调）开局执行 **Linux 第 5 轮毕业考**（在 `Git Bash` 探查 `data/cardekho_used_cars.csv`）+ **12-06 首批 6 项 Pandas `+7` 天跨周回测** + Day 15 3 点终检（`subplots` `set_` / `boxplot` 原始序列 / `duplicated()`）+ 3 分钟更新 W2 周度指标 → 将 `blackbox3_cars.py` 整理为 `src/clean_cars.py`（修 `Mashindra` 拼写）并产出第 1 张高清图（当日总计控制在 1.5–2h，拆分兼顾开题 PPT）。

### Day 16（2026-12-06｜阶段一｜Linux 毕业 + 首批 +7 回测 + `clean_cars.py` 第 1 张图）
- **今日学习内容**：
  - **Linux 第 5 轮毕业考通关**：在 `Git Bash` 零提示使用 `pwd`、`cd`、`head -n 5`、`tail -n 3`、`grep 'Porsche'`、`cp`、`rm`、`cd ..` 探查 1.4MB 真实二手车表 `data/cardekho_used_cars.csv` 全部零报错跑通（首轮 `ls` 漏 `-la` 后补敲 `ls -lh` 确认大小后正式毕业）；
  - **12-06 首批 6 项 Pandas `+7` 回测与 Day 15 遗留终检**：完成全部 6 项 `+7` 回测（`sort_values` 接返回值、`.all()` 一次通过；`describe()` 与 `read_csv header=None` 主干通过，补全极差 `max - min` 与换列名 `header=0`；复合筛选括号/`<=`空格及列级 `.isin` 纠偏通过），并梳理清 `assert df.duplicated().sum() == 0`、`ax.set_`、`boxplot` 传原始分组列表原理；
  - 结算 W2 周度 4 项效果跟踪指标。
- **实操产出**：
  - 将 [src/blackbox3_cars.py](src/blackbox3_cars.py) 整理升级为工程版 [src/clean_cars.py](src/clean_cars.py)（更新顶部真实模块说明、新增 `.all()` 业务范围 `assert` 校验、修复第 44–45 行初版 `.all() == 0` 触发的 `AssertionError`、补齐 `brand_top5.reset_index(drop=True)`）；
  - 编写跑通第 1 张高清图：面向对象 `fig, ax = plt.subplots(figsize=(8, 5))` 绘制并保存 **`out/cars_brand_top5.png`**（`dpi=300`、`ascending=True`、`height=0.5`、`fontsize=10`、`ax.set_` 标题与坐标轴、`os.path.exists` 校验），零报错跑通全脚本（`15411 → 15244 → 15233` 行）。
- **抽查与掌握度**：
  - 已稳固/过关：Linux 常用 10 词毕业；Pandas 3.x 改表接返回值；`.all()` 校验与防 `.sum()` 漏检；`ax.set_` 前缀、`barh` 升序排列 + `height=`、`savefig` 先于 `close()`。
  - 待复核/新暴露习惯点：闭卷抽查暴露复合条件漏右括号与 `< =` 多空格、整表调 `.isin`、`assert df.duplicated()` 漏 `.sum() == 0`、`set_xlabel` 误代 `tick_labels=` 且拼成 `tick_lables`；实操 `clean_cars.py` 曾写 `.all() == 0`（经一轮方向提示自行用 `print`/原理改通，曾写 `==1` 已顺手省去）；第 1 张图尚可顺手补 `ax.set_xlim(0, 5600)` 与 `bbox_inches='tight'` 留白。
- **明日精确第一步**：开局 2 分钟闭卷快测 **`12-07` 到期的 3 项 Pandas `+7` 回测**（`pd.to_numeric`+清洗顺序 / 多列 `assert .all().all()`+空值通行证 / 连续窗口 `rolling(2)` 须按时间升序全量算）+ 10 秒快抽 **`boxplot([序列1, 序列2], tick_labels=[...])`** 与 `header=0` → 在 [src/clean_cars.py](src/clean_cars.py) 补上第 1 张图 `set_xlim(0, 5600)`/`bbox_inches='tight'` 并继续画出**第 2、3 张高清分析图**（变速箱/车龄对比图 & 车价箱线图） → 统一 `git commit` + `git push` 上 GitHub（当日维持 1.5–2h 兼顾 PPT）。

### Day 17（2026-12-07｜阶段一｜12-07 +7 回测 + `clean_cars.py` 3 图完结 + 黑盒 #4 智驾全流程）
- **今日学习内容**：
  - 完成开局 `12-07` 到期 3 项 Pandas `+7` 回测（`rolling` 窗口与 `header=0` 一次过关；`pd.to_numeric` 赋值左值与多列 `assert` `.all().all()` 经一轮纠偏改通）及 `boxplot` 标签快抽（暴露 `tack_lables` 拼写后于当日两份代码实操均一次写对 `tick_labels=` 过关）；
  - 新学多车分车滑窗组合写法 **`df.groupby('car_id')['ego_speed'].rolling(3).mean().reset_index(level=0, drop=True)`**（先按 `['car_id', 'timestamp']` 升序排，再剥掉 MultiIndex 第 0 层索引），并即时写入 [notes/cheatsheet.md](notes/cheatsheet.md#L160-L165)；
  - 实战踩通 3 个工程可视化与边界要点：极端长尾离群值压扁箱线图时用 `1×2`（左全貌 + 右聚焦 `set_ylim(0, 450)`）兼顾真实性与可读性；多子图大图总标题用 `fig.suptitle()` 而非 `plt.title()`；`boxplot` 遇到合法 `NaN` 会画空箱，切片取列后须临时 `.dropna()`。
- **实操产出**：
  - 补全并跑通 [src/clean_cars.py](src/clean_cars.py)（零报错零警告，补第 1 张图 `set_xlim(0, 5600)`/`bbox_inches='tight'`，新增第 2 张 `out/cars_transmission_type_boxplot.png` 与第 3 张 `out/cars_age_analysis.png` 均标清“万卢比”与 `os.path.exists` 校验），完成 GitHub 推送（`b521a91`）；
  - **独立完成第 4 次全流程智驾黑盒挑战（清洗 → 关联 → 滑窗/分箱 → 2 张图）**：针对 615 行脏路测表 [data/blackbox4_road_frames.csv](data/blackbox4_road_frames.csv) + 7 行配置表 [data/blackbox4_car_config.csv](data/blackbox4_car_config.csv) 编写跑通 [src/blackbox4_eval.py](src/blackbox4_eval.py)（清洗关联得 `586` 行导出 `out/blackbox4_clean.csv`，5 条硬 `assert` 全通，生成 `out/blackbox4_charts.png` 与 `out/blackbox4_bar_chart.png`，定位 `ramp + foggy` 最高接管率 `0.286` / 中位 `min_ttc=2.015s`、中速 `245` 帧及 `HW4.0` 接管率降至 `0.04`），并推送 GitHub（`2f06539`）。
- **抽查与掌握度**：
  - 已稳固/过关：`boxplot` 传原始序列 + `tick_labels=`（两次实操一次写对进 `12-11` `+7` 回测）；`merge` 维表去重 + `assert len` 防暴涨；`pd.cut(..., include_lowest=True)` + `observed=False`；`fig.suptitle()`、`tight_layout()`、`bbox_inches='tight'`；`groupby` + `rolling(3)` + `reset_index(level=0, drop=True)`。
  - 待复核/新暴露习惯点：开局闭卷与黑盒初稿两次再现 `df = pd.to_numeric(df['col'], ...)` 覆盖整张表；黑盒初稿曾漏 `min_ttc.isna()` 空值通行证误删 79 条安全帧、`assert` 把合法范围接 `.sum() == 0` 触发 `AssertionError`、乱序表未按 `timestamp` 升序即 `drop_duplicates(keep='last')`、`.isin('rainy')` 传裸字符串且漏外框 `df[...]`、及改完数后结论曾留旧数字 `207`（复盘后均已亲手改准同步）；`blackbox4_eval.py` 末尾仍留 `g1`/`g2`/`g3` 临时命名习惯待收口。
- **明日精确第一步**：开局直接执行 **25 分钟脱 AI 外部校准**（15 分钟无 AI 外部公开真题 + 10 分钟不看注释口述 `clean_cars.py` / `blackbox4_eval.py` 并接 3 道面试官追问），达标即勾选 **M5 通关** → 浏览器轻启 **SQL 之母（`sqlmother.yupi.icu`）第 1–10 关** 并把基础 SQL 语法写入 `notes/cheatsheet.md`（明日无到期回测，下次到期为 `12-09` 的 `pd.cut` 与 `merge`）。

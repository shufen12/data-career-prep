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


### Day 18（2026-12-08｜阶段一｜首次脱 AI 外部校准达标 → M5 通关 + 推进 SQL 之母第 1–19 关至 `HAVING`）
- **今日学习内容**：
  - 完成开局 2 分钟闭卷快抽（列级赋值 `df['speed'] =` 与 `.isin([...])` 传列表过关；30 秒纠偏补全 `to_numeric` 下划线、外框 `df[...]`、`'min_ttc'` 引号与 `.isna()` 括号）；
  - **首次 25 分钟脱 AI 外部校准达标（正式勾选 M5 通关 ✅）**：
    - 上半场（16 分钟无 AI 外部公开真题，85/100）：针对 GitHub 开源 `pandas_exercises` 经典数据集 [data/chipotle.tsv](data/chipotle.tsv)（4622 行）独立编写并零报错跑通 [src/calib1_chipotle.py](src/calib1_chipotle.py)（完成 `sep='\t'` 读取、金额去 `$` 转浮点、`nunique()` 订单/菜品粒度、销量 Top 3、单价计算与筛选、总营收 `34500.16` 及订单汇总），事后自主订正 `notna()` / `>` / `.str.strip()` 并主动追问搞懂**无行主键交易流水表严禁整行去重**的业务本质；
    - 下半场（10 分钟代码口述 + 面试 3 追问，80/100）：用大白话讲通 `blackbox4_eval.py` 全流程与 `clean_cars.py` 均值/中位数及左右双箱线图设计，并补齐 3 处面试深挖口径（先统一格式再去重 & 排序配 `keep='last'`、`min_ttc` 为空指无近距前车的畅通安全帧而非“没撞”、不分组滑窗会跨车串行）；
  - **加速推进 M6（SQL 之母第 1–19 关至 `HAVING`）**：完成第 1–10 关单表查询（`SELECT`/`WHERE`/`ORDER BY`/`LIMIT OFFSET`）与晚间加餐第 11–19 关（聚合函数、`GROUP BY`、`HAVING`、`CASE WHEN`），全部语法及 Pandas 对照表已写入 [notes/cheatsheet.md](notes/cheatsheet.md#L475-L518)；主动深挖吃透 **`AND` 优先级高于 `OR`、`WHERE` vs `HAVING` 流水线执行顺序与性能差异、`GROUP BY id, name` 严格语法原理**；完成 4 道综合巩固题（找错排雷 + `COUNT` 三兄弟 + A 组智驾路测 + B 组二手车分箱）。
- **实操产出**：
  - 独立编写跑通外部校准脚本 [src/calib1_chipotle.py](src/calib1_chipotle.py)（数据源 [data/chipotle.tsv](data/chipotle.tsv)）；
  - 浏览器一口气通关 `sqlmother.yupi.icu` **第 1–19 关**（覆盖单表查询、聚合、`GROUP BY`、`HAVING`）；
  - 在 VS Code 新建并编写 [sql/day18_practice.sql](sql/day18_practice.sql)（2 条真实岗位全链路 SQL），并通过 Python `sqlite3` 在真实 `out/blackbox4_clean.csv` 与 `out/car_clean.csv` 上**零报错双查询跑通**（结果 `ramp+foggy=0.29` 与 `4-6年=6211辆` 与 Pandas 脚本严丝合缝）；
  - 追加 [notes/cheatsheet.md](notes/cheatsheet.md#L475-L518) 第 9 节 SQL 基础与聚合分组速查。
- **抽查与掌握度**：
  - 已稳固/过关：Pandas 独立脱 AI 实战主骨架；SQL 单等号 `=`、`OR` 套括号、`BETWEEN`、`IS NOT NULL`、`GROUP BY` 多字段、`HAVING` 用原聚合函数、`ORDER BY DESC`、`LIMIT n OFFSET m`、`CASE WHEN ... THEN ... ELSE ... END` 内部结构；深度理解 `WHERE` vs `HAVING` 执行流水线、无主键流水表不去重原则与 `GROUP BY id, name` 原理。
  - 待复核/新暴露习惯点：① Pandas 禁空列不可惯性套 `isna() |` 空值通行证（进 `12-14` `+14` 毕业考）；② SQL 初学暴露 `SELECT * DISTINCT` 混用、`= IS NULL`、`AS`/`CASE WHEN` 错放 `WHERE` 后面、`COUNT(*)` 初写 `SUM(*)`、`COUNT(DISTINCT col) AS` 别名错塞括号内、`SELECT` 多塞未分组的 `WHERE` 过滤列 `ego_speed` 与漏逗号（全部经阻力提示自行修通并真库跑通，进 `12-09` 开局 `+1` 短期追查）。
- **明日精确第一步**：开局 2 分钟闭卷复核 **`12-09` 到期 2 项 Pandas `+7` 回测**（`pd.cut(..., include_lowest=True)` 与 `merge` 防行暴涨）+ **SQL 基础/聚合 `+1` 追查**（`COUNT` 三兄弟 / `IS NULL` / `WHERE` vs `HAVING` / `CASE WHEN` 放 `SELECT`） → 3 句大白话扫盲 SQL 多表 `JOIN` 与子查询并将语法写入 `notes/cheatsheet.md` → 浏览器推进 **SQL 之母第 20–30+ 关**（全力保障 12/10 答辩前最后一遍过稿，1.5h 轻松推）。


### Day 19（2026-12-09｜阶段一｜SQL 之母全通关（M6 前半收官 ✅）+ 7 条真库 SQL 全链路打通）
- **今日学习内容**：
  - 完成开局 `12-09` 到期 2 项 Pandas `+7` 回测（`pd.cut(..., include_lowest=True)` 一次通过；`merge` 防行暴涨逻辑通过，补记 `assert len == len` 双等号）与 SQL 基础/聚合 `+1` 追查（`COUNT` 三兄弟、`IS NOT NULL`、`HAVING`、`CASE WHEN` 过关，厘清分组 `SELECT` 中 `COUNT(col)` 合法而裸列 `ego_speed` 非法）；
  - 3 句大白话扫盲 SQL 多表 `JOIN`、子查询与 `UNION`，并在浏览器正式通关 **SQL 之母（`sqlmother.yupi.icu`）第 20–30+ 全部关卡**（涵盖 `EXISTS`、多表 `JOIN`、`LAG`/`LEAD` 开窗），**M6 前半提前 7 天正式通关 ✅**；
  - 主动深挖并吃透 **5 个底层核心问题**：`EXISTS (SELECT 1 ...)` 占位原理与何时严禁写 `1`、右表未去重时 `LEFT JOIN` 会行数爆炸及 SQL 子查询就地去重法、`ORDER BY ... LIMIT N` vs `ROW_NUMBER()` 选型边界、`ROW_NUMBER()` 前置 `IS NOT NULL` 去空原理、以及**“什么时候必须用子查询 vs 什么时候用 `WHERE / HAVING / JOIN / LIMIT` 一层搞定”**；同步将第 9 节扩写重构为《SQL 全景速查手册》（含具体小表例子与 8 条排雷表）。
- **实操产出**：
  - 搭建 `sqlite3` 真实多表沙盒 [src/run_sql_day19.py](src/run_sql_day19.py)（加载 586 行 `road_frames`、6 行去重 `car_cfg`、原始脏表 `raw_car_cfg`、4 行维保记录 `car_maintenance` 及 15233 行 `used_cars`）；
  - 在 VS Code 独立编写并零报错跑通 4 份真库 SQL 脚本共 7 条全链路查询：
    1. [sql/day19_practice.sql](sql/day19_practice.sql)：多表 `LEFT JOIN` + `GROUP BY hw_version` 统计接管率（`HW4.0=0.0383` 与 Pandas 结果吻合）与 `ROW_NUMBER()` + `FROM (...) AS t` 取各类变速箱最贵前 2 款车；
    2. [sql/day19_drill.sql](sql/day19_drill.sql)：标量+`IN` 子查询筛深圳高速帧、`NOT EXISTS (SELECT 1 ...)` 揪出未保养车辆 `C02`/`C04`、`LEFT JOIN` + `ROW_NUMBER()` 定位沪深两地 `min_ttc` 最低前 2 帧；
    3. [sql/day19_boss.sql](sql/day19_boss.sql)：脏表 `raw_car_cfg` 去重子查询 + `LEFT JOIN` + `LAG()` 分车开窗 + 派生表过滤，挖掘上海车队车速骤降 Top 10（定位 `HW2.0` 占 7/10、`C02` 占 5/10）；
    4. [sql/day19_extra.sql](sql/day19_extra.sql)：晚间加练 `WHERE` 固定筛（5 座+自动挡）+ `HAVING COUNT(*) >= 50 AND AVG(selling_price) > (SELECT AVG(selling_price) FROM used_cars)` 标量子查询，精确区分何时用/不用子查询（出 7 个品牌，Jaguar/BMW/Benz/Audi 居前）；
  - 全面重构扩写 [notes/cheatsheet.md](notes/cheatsheet.md#L475-L707) 第 9 节《SQL 全景速查手册》（首轮已推 `52403f9`，晚间加练与打卡同步落盘）。
- **抽查与掌握度**：
  - 已稳固/过关：`pd.cut(..., include_lowest=True)`（+7 通过）；SQL `COUNT` 三兄弟/`HAVING`/`IS NOT NULL`/`CASE WHEN`；`EXISTS (SELECT 1)` vs 标量/`IN` 子查询边界；`ORDER BY ... LIMIT N` vs `ROW_NUMBER()` 分组 Top-N 边界；`PARTITION BY car_id` 防跨车串行；`WHERE`/`HAVING` 与标量子查询混搭选型。
  - 待复核/新暴露习惯点：初轮实战暴露 6 处高频细节坑（均已阻力排通并记入 `cheatsheet.md` 9.6 节）：① `IN (SELECT city)` 列未与外层 `car_id` 对齐；② `FROM (...) AS t` 括号内外 `a`/`t` 作用域混用；③ `IS NOT NULL` 写在外层导致升序 `NULL` 抢走 `rn=1,2`；④ 同层 `SELECT` 互引刚起的 `prev_speed` 别名；⑤ 外层 `ORDER BY t.speed_drop` 误带内层表前缀 `t.`；⑥ 晚间加练在 `HAVING` 误拿裸列 `selling_price` 代替 `AVG(selling_price)` 与全表均价比较（另有 `avg_prine` 拼写及偶现 `WHERE` 逗号/双下划线笔误），全部进下次开局 `+1` 短期追查。
- **明日精确第一步**：**12/10（周四）上午全力开题答辩，下午不开新课，专心复习巩固 Day 18–19 SQL**（第 12 项 Matplotlib `+7` 回测顺延至 `12-11` 与第 13 项合并）。下午开局先针对今天不熟练的 6 个点做 2 分钟闭卷快查（`IN` 列对齐、`(...) AS t` 内外 `a/t` 作用域、升序 `ROW_NUMBER` 前置 `IS NOT NULL`、同层 `SELECT` 禁互引新别名 & 外层 `ORDER BY` 不加 `t.`、`HAVING` 必套聚合函数、何时用/不用子查询），随后出 2–3 道针对薄弱点的真库强化练手题（**严格只新建空白练习文件，题目与全部表名/列名直接贴在聊天框**）加深印象！


---

## 归档快照（2026-12-12 学习系统 2.0 升级归档）

> 说明：2026-12-12 升级至 2.0 Offer-ROI 提效版时，将 Day 20 热区日志、已完成的第一阶段执行微调表、以及结业交还 IDE/词典的 15 项复测表与 Linux 5 轮表归档至此，保持热层交接单 `< 15 KB`。

### 阶段一已完成里程碑快照（M1–M5 & M6 前半）
- [x] **M1（11/22–11/30）**：黑马 Python 第 8 章（文件操作）+ 第 9 章（异常/模块/包/pip），跑通 `pip install pandas matplotlib`
- [x] **M2（11/22–11/30）**：GeekHour 30 分钟 Linux 命令行 + 安装 Git，盲敲 10 条常用命令
- [x] **M3（11/22–11/30）**：GeekHour 一小时 Git（`BV1HM411377j`）+ 注册 GitHub + 首次 `push` 3 次提交
- [x] **M4（12/01–12/02｜11-24 提前完成）**：调研 11 份去重真实 JD（A 组 4 份 + B 组 7 份），完成高频技能词统计与市场校准
- [x] **M5（11/24–12/08｜原 12/12，提前 4 天正式通关 ✅）**：清空尚硅谷 Pandas（022–052 集）+ Matplotlib（053–060 集）全视频；完成 Linux 5 轮毕业考、4 次黑盒挑战、`clean_cars.py`（3 图）+ `blackbox4_eval.py`（2 图）推 GitHub，并于 `12/08` 达标通过首次 25 分钟脱 AI 外部校准（Chipotle 真题 85/100 + 代码口述追问 80/100）
- [x] **M6 前半（12/08–12/09｜原 12/16，提前 7 天正式通关 ✅）**：浏览器通关 SQL 之母（`sqlmother.yupi.icu` 全部 30+ 关），并用 `sqlite3` 真库跑通 7 条涵盖 `LEFT JOIN`、子查询、`NOT EXISTS`、`HAVING` 标量比较与 `ROW_NUMBER`/`LAG` 的实战 SQL，完美避让 12/10 答辩日

### 已完成日级执行微调表（12/06 – 12/12）
| 日期（星期） | 学业并行 | 建议时长 | 到期必测复盘（10–25 分钟） | 当日主线任务 |
|---|---|---|---|---|
| **12/06（日）✅** | 拆分做 PPT | 1.5–2h | Linux 第 5 轮毕业考 + Pandas 首批 6 项 `+7` 回测 + Day 15 3 点终检 + W2 复盘 | `blackbox3_cars.py` 整理为 `src/clean_cars.py`（修拼写/补校验）+ 写出第 1 张高清图 `out/cars_brand_top5.png` |
| **12/07（一）✅** | 拆分做 PPT/初稿演练 | 1.5–2h（充裕加练） | Pandas 第 7–9 项 `+7` 回测 + `boxplot` 快抽 | 补齐 `clean_cars.py` 3 张高清图并推 GitHub（`b521a91`）+ 额外独立完成第 4 次全流程智驾黑盒 `blackbox4_eval.py`（清洗+关联+分车滑窗+2 图）并推送（`2f06539`） |
| **12/08（二）✅** | PPT 终稿与掐表熟稿 | 1.5–2h（充裕加餐） | —（开局 2 分钟复盘 Day 17 复发坑） | 首次 **25 分钟脱 AI 外部校准达标**（Chipotle 真题 85/100 + 代码口述 80/100）→ **M5 正式通关**；一口气推进 **SQL 之母第 1–19 关**（至 `HAVING`）+ 4 题实战验收（`sql/day18_practice.sql` 在 `sqlite3` 真数据跑通） |
| **12/09（三）✅** | 答辩前最后一遍过稿 | 1.5h（充裕加练） | Pandas 第 10–11 项 `+7` 回测（通过）+ SQL 基础/聚合 `+1` 追查（过关） | **通关 SQL 之母全部 30+ 关（M6 前半提前 7 天收官 ✅）**；扩写《SQL 全景速查手册》[notes/cheatsheet.md](notes/cheatsheet.md#L475-L707) 并零报错跑通 `day19_practice` / `day19_drill` / `day19_boss` / `day19_extra` 共 7 条真库 SQL |
| **12/10（四）✅** | **上午开题答辩** | 下午巩固 | *上午答辩优先*（第 12 项 Matplotlib `+7` 顺延至 12/11）+ 下午 SQL `+1` 薄弱点闭卷追查（通过） | **不开新课专注巩固 SQL**：零报错盲写跑通 [sql/day20_practice.sql](sql/day20_practice.sql)（3 题）+ [sql/day20_boss.sql](sql/day20_boss.sql)（6 合 1 综合题）；吃透 `IN` vs `EXISTS`/`NOT EXISTS` 底层原理与《复杂 SQL 五步拆解流水线》落盘 `cheatsheet.md` |
| **12/11（五）✅** | 启动结课论文 | 2–3h | 合并完成 Matplotlib 第 12–13 项 `+7` 回测（主干/纠偏通过）+ SQL 薄弱点 `+1` 追查 | 看完 **戴师兄 SQL 进阶**核心 3 块（`JOIN`/子查询/窗口函数，跳过云库/Tableau）；厘清标准执行顺序与 `WITH`、`1.0 *` 浮点除法写入 `cheatsheet.md`；独立写出 `src/build_cars_db.py` 建好持久化 `out/cars.db`（15,233 行）并跑通 `sql/day21_cte_window.sql` 2 题 |
| **12/12（六）✅** | 推进结课论文 | 2–3h | Day 21 SQL/建库薄弱点 `+1` 快抽（5/5 主干过关，盯 `assert ==`） | 看完 **戴师兄 SQL 进阶剩余两大刷题精华（`小试牛刀` + `不断提升`，M6 视频全部清空 ✅）** + 在 `out/cars.db` 独立跑通 [sql/day22_m7_preview.sql](sql/day22_m7_preview.sql) 3 条 M7 副项目预演综合 SQL（条件计数+帕累托累计份额+双 CTE 分组对比+自主假设验证辛普森悖论） |

### 15 项跨周复测表归档快照（Pandas/Matplotlib 语法与拼写于 2026-12-12 结业交还 IDE Linter 与词典）
| 必背结构 / 易错心智模型 | 暴露日 | 短期过关（+1/+3） | +7 天回测 | +14 天毕业考 / 2.0 处置 | 状态 |
|---|---|---|---|---|---|
| `df[(条件1) & (条件2)]` 外层套 `df[...]` + 括号 | 11-29 | `[x]` 12-02 通过 | `[x]` 12-06 纠偏通过 | 2.0 结业（交还 IDE 报错提示+真实项目高频复用） | 已归档 |
| `df['列'].isin(['A','B'])` 列级列表匹配 | 11-29 | `[x]` 12-03 闭卷+实操通过 | `[x]` 12-06 纠偏通过 | 2.0 结业（交还 IDE+词典） | 已归档 |
| Pandas 3.x 改表接返回值（`sort_values`/`reset_index`/`drop_duplicates`） | 11-27 | `[x]` 12-03 纠偏后通过 | `[x]` 12-06 一次通过 | 2.0 结业（主干已稳） | 已归档 |
| 布尔聚合 `.any()` vs `.all()` 与 `df.loc[布尔Series, 列]` | 11-29 | `[x]` 12-03 纠偏后通过 | `[x]` 12-06 一次通过 | 2.0 结业 | 已归档 |
| `describe()` 离散度口径（`std/mean` 比例 + 极差 `max-min`） | 11-26 | `[x]` 12-02 主干通过 | `[x]` 12-06 主干通过 | 2.0 结业（口述口径并入口袋卡） | 已归档 |
| `read_csv` 中 `header=None` vs `header=0` 与 `names=` 配合 | 11-25 | `[x]` 11-29 通过 | `[x]` 12-06 `header=None`通过 | 2.0 结业（归入只读词典） | 已归档 |
| `pd.to_numeric(..., errors='coerce')` + 清洗顺序 | 11-30 | `[x]` 12-02 黑盒通过 | `[x]` 12-07 纠偏通过 | 2.0 结业（核心清洗口径并入口袋卡） | 已归档 |
| 多列 `assert` 用 `.all().all()` 与空值通行证 `isna() \| (...)` | 11-30 | `[x]` 12-07 补全 | `[x]` 12-07 纠偏通过 | 2.0 结业（归入口袋卡面试口述） | 已归档 |
| 连续窗口 `rolling(2)` 须在按时间升序的全量表算 | 11-30 | `[x]` 12-07 补全 | `[x]` 12-07 一次通过 | 2.0 结业（口述口径并入口袋卡） | 已归档 |
| `pd.cut(..., include_lowest=True)` + `.dt.day_of_week` + `groupby(..., as_index=False)` | 12-02 | `[x]` 12-03 通过 | `[x]` 12-09 一次通过 | 2.0 结业 | 已归档 |
| `merge` 防行暴涨：`.str.strip().str.upper()` + 维表去重 + `how='left'` + `assert len` | 12-02 | `[x]` 12-03 通过 | `[x]` 12-09 逻辑通过 | 2.0 结业（`=`/`==` 交还 IDE Linter） | 已归档 |
| Matplotlib 防白图与 `barh`/`pie` 坑（`savefig`/`height=`/`pie` 聚合） | 12-03 | `[x]` 12-05 闭卷通过 | `[x]` 12-11 主干通过 | 2.0 结业（拼写与参数交还 IDE+词典） | 已归档 |
| Matplotlib 多子图 `subplots` + 箱线图 `boxplot` & `tick_labels=` | 12-04 | `[x]` 12-07 通过 | `[x]` 12-11 纠偏通过 | 2.0 结业（绿区 AI 提速+词典） | 已归档 |
| SQL 基础单表查询（`SELECT [DISTINCT] ... WHERE ... IS NULL ... ORDER BY ... LIMIT`） | 12-08 | `[x]` 12-09 过关 | 并入每日 OJ 实战 | 2.0 起直接以每日限时 OJ 真题检验 | 升级 OJ 检验 |
| SQL 聚合分组与条件分支（`COUNT` 三兄弟 + `WHERE/HAVING` + `GROUP BY` + `CASE WHEN`） | 12-08 | `[x]` 12-09 纠偏过关 | 并入致命坑 #1/#4 | 转入交接单 2.0 致命坑红线表持续盯防 | 转入致命坑表 |

### Linux 高频命令 5 轮间隔强化毕业记录（2026-12-06 正式毕业）
| 轮次 | 日期 | 状态 & 记忆记录 |
|---|---|---|
| **第 1 轮** | 2026-11-22 | `[x]` 已完成（`Git Bash` 3 关实操 + 10 题盲写） |
| **第 2 轮** | 2026-11-23 | `[x]` 已完成（`echo >>`、`head -n`、`mv`、`rm -r`） |
| **第 3 轮** | 2026-11-25 | `[x]` 已完成（场景串联闭卷） |
| **第 4 轮** | 2026-11-29 | `[x]` 已完成（终端实操混考） |
| **第 5 轮** | 2026-12-06 | `[x]` **2026-12-06 正式毕业**（`Git Bash` 探查 1.4MB `cardekho_used_cars.csv`，`pwd/cd/head/tail/grep/cp/rm/ls -lh` 全通） |

### Day 20（2026-12-10｜阶段一｜答辩日 SQL 专项巩固 + 6 合 1 综合题 + 深度拆解方法论）
- **今日学习内容**：
  - 完成开局 2 分钟 Day 18–19 SQL 易错点闭卷复盘（准确找出 4 处排雷坑并答对升序 `ROW_NUMBER` 去空防占位及 `FROM (...) AS t` 作用域，当场纠偏“同层 `SELECT` 不可挪去 `WHERE` 而是重用原始聚合表达式”）；
  - 在完全空白文件模式下针对薄弱点完成 4 条真库 SQL 强化实战（3 题专项 + 1 题 6 合 1 智驾车队巡检综合题），全部经阶梯式阻力排错独立改通并零报错验收；
  - 主动深挖并彻底吃透两大核心难点：① **`IN` vs `EXISTS` / `NOT EXISTS` 底层执行流与 `NOT IN` 遇 `NULL` 全归零原理**；② **《复杂综合 SQL 五步拆解流水线》（从内往外搭乐高 + 增量运行调试法）**，并同步落盘写入 [notes/cheatsheet.md](notes/cheatsheet.md#L708-L725)（9.6 第 9 条 + 9.7 节）。
- **实操产出**：
  - 独立编写并零报错跑通 [sql/day20_practice.sql](sql/day20_practice.sql)（3 条查询：① `IN` 子查询 + `HAVING` 标量比较 + 同层差值，跑出 0 行后敏锐质疑反向验算确认真实边界；② `used_cars` `WHERE` vs `HAVING` 分工零多余子查询，输出 CNG/Petrol/Diesel 3 组；③ `LEFT JOIN` + 升序 `ROW_NUMBER` 内层去空定位各传感器最危险前 3 帧，`Pure_Vision` 前 3 帧全跌至 `0.30s`）；
  - 独立编写并零报错跑通 6 合 1 综合题 [sql/day20_boss.sql](sql/day20_boss.sql)（`raw_car_cfg` 脏表去重子查询 + `LEFT JOIN` + `NOT EXISTS` 筛未维保车 + `LAG` 分车开窗 + 外层 `CASE WHEN` 风险分级，精确输出 8 行急刹记录且 `C02` 零重复暴涨）；
  - **晚间加战零报错通关终极 Boss 题 [sql/day20_ultimate_boss.sql](sql/day20_ultimate_boss.sql)**（实战验证五步拆解法：脏表去重 + `LEFT JOIN` + 多条件 `EXISTS` + 标量子查询均速阈值 + 升序 `ROW_NUMBER` 内层去空 + 三段 `CASE WHEN`，一轮提示即自修“低速帧抢名次”将 1 行修正为精准 6 行：`HW2.0/HW3.0/HW4.0` 各前 2 帧）；
  - 补充 [notes/cheatsheet.md](notes/cheatsheet.md#L708-L725)（`NOT IN` 遇 `NULL` 排雷 + 9.7 节复杂 SQL 五步拆解流水线）。
- **抽查与掌握度**：
  - 已稳固/过关：`IN` 里外列对齐、同层 `SELECT` 不互引新别名、`HAVING` 左边套聚合函数且不乱套 `ROUND`、`WHERE` vs `HAVING` 选型（不滥用多余子查询）、`ORDER BY` 不乱带表前缀、三段 `CASE WHEN` 分级、结果异常（0 行/1 行）时主动质疑核验的数据直觉、`IN` vs `EXISTS` 底层逻辑、以及**五步从内往外搭乐高法**（终极 Boss 首稿结构一次成型、内层 `IS NOT NULL` 一次放对、自行看终端报错修 `frames_id`）。
  - 待复核/新暴露习惯点：① 两次 `GROUP BY` 查询初稿均漏把分组列放进 `SELECT`；② 终极 Boss 初稿把“车速高于均速”误放外层导致低速帧抢走 `ROW_NUMBER` 前 2 名（已 5 分钟自行移回内层改通，记住铁律：**凡是限定 Top-N 候选池的条件一律放内层 `WHERE`**）；③ 细节笔误（`car_cfgs`、`lag` 拼 `log`、`partition` 漏 `by`、`>` 漏等号、`.sql` 注释错用 Python `#` 而非 `--`）；④ 业务结论须严守统计分母口径（区分“Top 8 中的 75%”与“全部未维保车 75%”，不漏报并列对象）。
- **明日精确第一步**：**Day 21（12/11 周五｜2–3h 穿插启动结课论文）**：开局 2 分钟闭卷复核 **合并到期的 Matplotlib 第 12–13 项 `+7` 回测**（`savefig` 顺序、`barh` `height=`/`ascending=True`、`pie` 先聚合+`.tolist()`、`subplots` `ax.set_`/`ax.legend`、`boxplot` 传原始序列+`tick_labels=`）+ **SQL 薄弱点快抽**（`GROUP BY` 必选分组列、升序 `ROW_NUMBER` 内层去空、`NOT IN` 遇 `NULL` 归零原因、五步自底向上拆解顺序） → 正式开看 **戴师兄 SQL 进阶**前半段（`JOIN` + 窗口函数/CTE `WITH`）并用 `sqlite3` 建持久化 `cars.db`（注：记得把 `day20_boss.sql` 末尾注释 `#` 改为 `--` 后统一 `git push` 存档）。

### Day 21（2026-12-11｜阶段一｜戴师兄 SQL 进阶核心 3 块 + 持久化 `cars.db` 建库 + `WITH` 窗口双题）
- **今日内容**：完成开局 Matplotlib `+7` 合并回测与 Day 20 SQL 追查；看完戴师兄 SQL 进阶核心 3 块（跳过云库/Tableau）；吃透标准 SQL 执行顺序、`WITH` 3 铁律与 `1.0 *` 浮点提升并写入 `notes/cheatsheet.md`。
- **实操产出**：跑通持久化建库 [src/build_cars_db.py](src/build_cars_db.py)（`out/cars.db` 15,233 行，带 `assert` 校验）及查库脚本 [src/run_cars_db.py](src/run_cars_db.py)；空白文件跑通 [sql/day21_cte_window.sql](sql/day21_cte_window.sql)（`ROW_NUMBER` vs `DENSE_RANK`、多段 `WITH` + 窗口聚合）；提交 Git `470c61f`。
- **掌握与教训**：`WITH` 与窗口聚合稳固；暴露第 2 题结论未对表核对 5 秒导致看偏、“`GROUP BY` 漏列”与 `NOT IN` 机理待盯。

### Day 22（2026-12-12｜阶段一｜戴师兄 SQL 全视频清空 ✅ + M7 副项目 3 条综合 SQL + 辛普森悖论自主验证）
- **今日内容**：开局 Day 21 追查 5/5 主干过关（仅 `assert` 漏双等号）；看完戴师兄 `小试牛刀` + `不断提升`，**M6 SQL 视频全清空 ✅**；掌握条件计数、全局/帕累托累计占比、条件均值 `AVG(CASE WHEN)` 禁 `ELSE 0` 写入 `notes/cheatsheet.md`。
- **实操产出**：零报错跑通 [sql/day22_m7_preview.sql](sql/day22_m7_preview.sql) 3 条 M7 诊断 SQL：① 主流品牌集中度与自动挡渗透率（前 6 占 81.77%）；② 车龄段×挡位占比与溢价（敏锐发现 `4-7年` 自动挡均价倒挂）；③ 自主追加 SQL 证伪验证为**豪车占比翻倍（30.98% vs 14.25%）导致的辛普森悖论**。同日经 `/grill-me` 升级至 **学习系统 2.0（Offer-ROI 版）**，并建立 `notes/mistake_log.md`，提前破冰牛客 SQL 3 题（`SQL201`/`SQL209`/`SQL210` 均 AC，2 题入错题重刷表，三大排名函数速辨已写入 `notes/pocket_cards.md`）。
- **掌握与教训**：自主提出假设并 SQL 证伪表现突出；仍暴露第 2 题中间 CTE `GROUP BY` 漏列、结论用模糊估词（需精确区间占比）及 `assert =` 笔误（已移交 IDE Linter）。

### Day 23（2026-12-13–14｜阶段一收口｜Linter 就位 + 牛客 9 题 AC + M7 SQL 4–5 通关 + 结论公式）
- **今日内容**：激活 VS Code `Pylance` + `Ruff`；完成牛客 `SQL214/215/217` 及 12/14 晚加练 6 题（`SQL220/231/232/233✓/241` + `大厂 SQL46`，累计 12 题，12/16 确认全部点绿）；提炼《业务级结论 3 段式公式》与 SQL 审题防翻车补丁（首尾差双 CTE、自连接 5 场景、`DELETE` 黑名单、多值串匹配）写入 [notes/pocket_cards.md](notes/pocket_cards.md) 第 5–6 节。
- **实操产出**：跑通 [sql/day23_m7_sql4_5.sql](sql/day23_m7_sql4_5.sql)（M7 **5/8 条**）：SQL 4 三类卖家渠道定价对比（发现 `Trustmark Dealer` 车最新却均价最低）；SQL 5 主流品牌（≥500 台）Top 3 车型与品牌均价溢价（独立排除 12 台小样本 `Triber` 并设高毛利门槛）。
- **掌握与教训**：`SQL217` 自主避开 `ORDER BY` 并复用 `to_date`；暴露下游误回查原表、跨粒度聚合塌缩、致命坑 #1 复发及 `to_date`/`1.0 *` 细节，已录 `mistake_log.md`（12-17 回炉），后续主攻牛客《大厂面试真题》+ 力扣 `SQL 50`。


### Day 24（2026-12-15｜阶段一收口｜2 题重测全 AC + 大厂较难 SQL40 AC + M7 SQL 6–7 通关｜论文仅余查重）
- **今日内容**：① 零 AI 盲写重测到期 2 题（`SQL201`/`SQL210`）均一次 AC 推进 R2（`12-22`），追问补齐 `SQL210` 双表 `to_date` 过滤；② 攻克牛客大厂较难题 `SQL40`（通过率 17.59%，累计 OJ **13 题**），吃透三表直连、MySQL `YEAR()/MONTH()` 与分组 Top-N 4 要素（含同分次键 `song_id ASC`）；③ 吃透 `JOIN` vs `LEFT JOIN`、`COALESCE` 外层置位、窗口分母内外层口径与 `LAG`+`FIRST_VALUE`；④ 结课论文仅余查重。
- **实操产出**：[sql/day24_m7_sql6.sql](sql/day24_m7_sql6.sql)（M7 **6/8**，并列双 CTE+`LEFT JOIN` 查 7 座+供给缺口，主动加全平台份额 `mkt_seg_share` 挖出非主流小众占 15.65%）；[sql/day24_m7_sql7.sql](sql/day24_m7_sql7.sql)（M7 **7/8**，`LAG`+`FIRST_VALUE` 拆 5 座汽/柴油 2–10 年折旧曲线，10 年残值率 40.55% vs 40.32%、柴油 2→3 年暴跌 -28.53%，结论跃升至 **82/100**）。
- **掌握与教训**：致命坑 #1 全天零复发；暴露跨粒度/关联边界连踩（右表 `COALESCE` 失效、机械拆双 CTE、单行 `CASE WHEN` 作分母），3 题入 `mistake_log.md`（12-18 回炉）并晋升致命坑 #5；待明日修 `day24_m7_sql6.sql` 第 26 行 `asmkt_seg_share` 漏空格。

### Day 25（2026-12-16｜M6 收口 ✅｜结课论文提交 + SQL OJ 5 题 AC 累计 18 题 + M7 SQL 8/8 压轴通关 + 严审标准固化）
- **今日内容**：① 按时提交结课论文 ✅ 并确认 12/14 晚加练 6 题全绿 ✅；② 厘清 MySQL 索引与优化 ROI 边界（排在 M10 与 M12.5）；③ 红区拿下 **5 道 SQL OJ**（`SQL223` + 牛客大厂 `SQL41–44`，累计 **18 题**）；④ 通过 M6 收口 **3 题拷问（85/100）**；⑤ 固化「业务结论生产级严审标准」（同步 Obsidian `preferences.md`）、「每日 4 道大厂 SQL 真题未满拒打卡」硬红线，并将《业务思维 4 问 & 10 词》+ 今日 3 条 SQL 干货写入 `notes/pocket_cards.md`（后已升级拆表入 `notes/kb/`）。
- **实操产出**：修 `day24_m7_sql6.sql` 第 26 行；跑通压轴 [sql/day25_m7_sql8.sql](sql/day25_m7_sql8.sql)（M7 **8/8 通关**，动态品牌均价 ≥190 万分层拆出豪车混杂：汽油 3→4 年 `+3.92%→-5.17%`、柴油 2→3 年 `-28.53%→-15.74%`、10 年柴油豪车占 `34.48%` 致全量均价虚高近一倍，普通车真实 10 年残值率汽油 `37.69%` 反超柴油 `32.20%`；结论三轮严审 `58→72→86/100` 过关）。
- **掌握与教训**：吃透 `CASE WHEN AVG` vs `AVG(CASE WHEN)`、`NOT EXISTS`、**Gaps & Islands 分桶**、`CONCAT('%')` 数值排序与“见连续先看表粒度（`DATEDIFF` vs `DATE_SUB`）”；`M7 SQL8`/`SQL41`/`SQL43`/`SQL44` 4 题入 `mistake_log.md`（12-19 回炉）。

### Day 26（2026-12-17｜阶段二开局｜Power BI 落地 2/3 页 + 两段双打卡定案 + SQL 重测 2 + 大厂 4 题 AC 累计 22 题）
- **今日内容**：① 官网直装 **Power BI Desktop 中文版**，实战掌握 Power Query 验型、6 个基础 DAX 度量值、2 个新建列（`车龄段`/`动态品牌层级 ≥190万`）与交叉筛选，拿下 **第 1–2 页看板**、两页闭环严审（`86`/`88` 分）与 3 题拷问（`80/100`）；② 经 `/grill-me` 确立「两段纯净切分 + 双打卡」机制；③ 后半段重测 2 题（`SQL46` 一次 AC 晋 R2、`SQL220` 漏主键重置 R1）+ 牛客大厂 4 题 AC（`SQL47–50`，累计 **22 题**）。
- **实操产出**：[powerbi/used_cars_dashboard.pbix](powerbi/used_cars_dashboard.pbix)（2 页看板 100% 对齐 SQL：`15,233` 车源、`77.5` vs `55.7` 万右偏 `+39.1%`、Dealer 占 62% 溢价 `+40.5%`、5 座自动挡辛普森悖论 `14.95%→33.11%`、3 年自动挡 7 座+ Toyota 51/115 台）；笔记已重构入 [notes/kb/_index.md](notes/kb/_index.md)。
- **掌握与教训**：吃透新建列 vs 度量值（踩透比率误建列得 `0.029`）、禁拿因变量切分组、先数后业排查、`TIMESTAMPDIFF` vs `DATEDIFF`、`INNER JOIN` 不滤非键 `NULL`、`GROUP BY → OVER() → DISTINCT`；`SQL47–50` 入错题本（12-20），`SQL220` 重置 `12-19`（错次 2）。

### Day 27（2026-12-18｜Power BI 3/3 封板 + 2K 截图 + README + SQL 累计 26 题 + 首场闪电战）
- **今日内容**：前半段 1.5h 完结第 3 页《剥离豪车真实折旧》，新增 `普通车平均售价_万` / `普通车2年残值率` 与 SQL 8 100% 对齐，过闭环严审（74→87）与 3 题拷问（75），导 2K PNG 并落地工程级 [README.md](README.md)；后半段重测 `SQL217`（晋 R2 `12-25`）、`SQL40`（重置 R1 `12-20` 错 2）+ 新题 `SQL51–54` AC（累计 **26 题**）+ 首场 2 题闪电战。
- **产出与教训**：封板 [used_cars_dashboard.pbix](powerbi/used_cars_dashboard.pbix)、3 张 2K 截图、[README.md](README.md)；吃透 DAX 同列覆盖、`IN`/`EXISTS` 半连接防膨胀、`ROW_NUMBER` 次键入窗、`DATE(col)` 及双明细日级升维左连；`SQL53/54` 入错题本（12-21），Pandas `rolling`/`transform` 入闪电战待复抽（12-21）。

### Day 28（2026-12-19｜阶段二提前 3 天封板 ✅｜简历 v0.5 + BOSS 试投 + SQL 累计 30 题 + 4 维粒度实战）
- **今日内容**：① 前半段验 GitHub 3 张 2K 截图无误 → 落地 0 虚构 **简历 v0.5**（MD/HTML/带蓝底证件照单页 A4 PDF，`resume/` 已 `.gitignore`）→ 过 3 题简历深挖拷问（71→86 过关）→ BOSS 试投与在线简历纠偏（删虚假“前 10%”排名、锁应届/经验不限池、首屏置顶技能与二手车项目）；② 后半段重测 `SQL220`（一次 AC 晋 R2 `12-26`）、`M7 SQL6`（重置 R1 `12-21` 错 2）+ 新题 `SQL55–58` AC（累计 **30 题** ✅）；③ 复盘 5 大高频追问并通关 4 维粒度解剖实战题，悟透星型模型「细连粗按粗表主键关联」；④ 2 题闪电战（纠偏 `pd.cut(..., include_lowest=True)` 与“百分点”非“百分比”）。
- **产出与教训**：本地简历套件 `resume/`（已 `.gitignore`）、[sql/day28_retest_sql6.sql](sql/day28_retest_sql6.sql)、[sql/day28_retest_sql5.sql](sql/day28_retest_sql5.sql)，增量更新 [sql.md](notes/kb/sql.md) 与 [mistake_log.md](notes/mistake_log.md)；吃透粒度公理、普通 `SUM` vs 窗口 `SUM() OVER` 内外层定口径、`LEFT JOIN` 左表主权与 `数字+NULL=NULL`、`ORDER BY` 禁排 `%` 串、`SUM(FLOOR)` vs `FLOOR(SUM)`；`SQL55/57` 入错题本（12-22）。**晚间 1h 消债加餐**：`M7 SQL5` 零提示一次 AC（23 行全对，晋 R2 `12-26`）、`SQL41` 独立写通分桶并补透“前置独立 CTE 去重（防 `OVER()` 先于 `DISTINCT`）”（重置 R1 `12-21`）、清空 Pandas `isna()` 待复抽（`rolling` 剥索引与 `transform` 延 `12-22` 复抽）。

### Day 29（2026-12-20 周日｜提前 3 天启 M8 nuScenes ✅ + 404×13 跑通 + SQL 34 题 + W4 周报）
- **今日内容**：① 绿区 `uv` 建 Python 3.12 `.venv_nuscenes` 并解压 `v1.0-mini` 至 `C:\nuscenes_data`；红区手写 [nuscenes_m8_explore.py](../src/nuscenes_m8_explore.py) 导出 `404×13` CSV（3 条 `assert` 全绿、18,538 框、重遮挡 29.6%、峰值 `scene-0061` 156 框），过闭环（**87**）、3 题拷问（**71**）及压测，小打卡入 [ad_nuscenes.md](kb/ad_nuscenes.md)；② 重测 `SQL40`/`SQL44` 双一次 AC 晋 R2（`12-27`）+ 新题 `SQL59–62` AC（累计 34 题）；③ 闪电战 2/2 全秒杀 + 更新 W4。
- **产出与教训**：吃透 `nusc.get` vs 字典取值、`visibility_token=='1'` 字符串、循环外归零、`while cur_token != ''` 防吞尾帧、`ABS` 入 `AVG`、`CAST AS SIGNED`、单层条件占比与 `DATEDIFF`；`SQL60–62` 入错题本（`12-23`），确立“分段一题一答”节奏。

### Day 30（2026-12-21 周一｜M8 提前 5 天封板 ✅ + 404×17 含 2Hz 质检与 3D 框实景图 + SQL 38 题）
- **今日内容**：① 红区独立写出 [nuscenes_m8_full.py](../src/nuscenes_m8_full.py) 导出 `404×17` CSV（5 条 `assert` 全绿，补齐 `vehicle_count`/`min_ped_dist`/`min_veh_dist`/分场景 `dt_s`/`vehicle.*` 8 子类）并调 `render_sample_data` 导 `out/scene0061_peak_frame.png` 实锤施工/护栏/卡车/挖掘机场景；闭环两轮严审 `62→89/100`（自主反推 20Hz 15–16 圈丢帧线），逐题过 3 题拷问（`62/100`，打通空旷 0 框保护、360° 全景 vs 前视 70° 与 2D 距离不分方向、近距 3.03m 先数后业四步 SOP），小打卡入 [ad_nuscenes.md](kb/ad_nuscenes.md)；② 重测 `M7 SQL6`（错 2）**零提示一次 AC 晋 R2（`12-28`）** ✅、`SQL41` 1 轮提示 AC（重置 R1 `12-23` 错 3）+ 新题 `SQL63–66` 全 AC（累计 **38 题**，17.49% 通过率 `SQL63` 零提示一次 AC）；③ 闪电战 1/2（业务分母与利润边界秒杀 ✅；DAX `CALCULATE` 同列内盖外与 `ALLEXCEPT` 留列拆余入待复抽 `12-24`）。
- **产出与教训**：[nuscenes_m8_full.py](../src/nuscenes_m8_full.py)、[day30_retest_sql6.sql](../sql/day30_retest_sql6.sql)，更新 [ad_nuscenes.md](kb/ad_nuscenes.md)/[sql.md](kb/sql.md)/[mistake_log.md](mistake_log.md)；踩透距离 `0`/`999万亿` 污染与缩进放内层、`df[df['dt_s'].dropna()...]` 索引错位、`ORDER BY` 必放最外层、三表三角闭环锁双键、`SQL41` 漏 `PARTITION BY` 与 `RANK()` 吐重复行；`SQL63`（主动入本）与 `SQL65` 入错题本（`12-24`）。

### Day 31（2026-12-22 周二｜提前 5 天启 M9 跑通 404×29 运动学表 + 首批双毕业 + SQL 42 题）
- **今日内容**：① 红区写出 [nuscenes_m9_kinematics.py](../src/nuscenes_m9_kinematics.py) 导 `404×29` 表（5 `assert` 全绿：真 `dt_s` 算速/加、两轮/四轮拆分守恒；最高速 `54.59 km/h`、急刹仅 `scene-0103` f13 `-3.25 m/s²`/`dt=0.399s`；`v>=2.0` 降噪后近距四轮 `88→19` 砍 78.4%，行人 `14→14`），过闭环（`56→91`）与拷问（`83`），小打卡入 `ad_nuscenes.md` & `pandas_python.md`；② 盲测 **R2 `SQL201`/`SQL210` 双一次 AC 首批毕业 🎉** + 新题 `SQL67–70` 全 AC（累计 42 题）；③ 闪电战复抽 `rolling`/`transform` 延 `12-25`。
- **产出与教训**：踩透 Pandas 4 大静默错数坑（`sort_values` 空沉底、裸 `dropna()`、`.notna().count()`、`if/assert` 吃整列与 `** (1/2)`）与 SQL 两层聚合/时间重叠/UV 不可加/禁直减 `DATETIME`（晋升致命坑 #4）；`SQL67–70` 入本（`12-25`）。

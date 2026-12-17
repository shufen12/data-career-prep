> **[已冷归档｜只读备份]** 本文件为旧版 857 行单文件速查字典，有效精华已拆迁融合至新版分域速查库 [notes/kb/_index.md](../kb/_index.md)，此处仅留作历史备份、不再更新。

# 学习知识速查字典（按需翻阅，日常对话不自动读取）

> **用途**：存放已学过、做项目怕忘的**高频语法、易错参数对比与防坑结论**。
> **使用原则**：平时开新对话**不需要**让 AI 读本文件（省上下文）；只有做题/写项目忘了写法、或每学完一块新知识想追加沉淀时，才按需翻阅或追加。

---

## 1. Python 文件操作与工程基础（Day 1–Day 2）

- **文件读写模板**：
  ```python
  with open('data/xxx.txt', 'r', encoding='utf-8') as f:
      lines = f.readlines()
  ```
  - 模式：`'r'` 读、`'w'` 覆盖写、`'a'` 末尾追加。
- **字符串不可变性**：`line.strip()` 不会改动原 `line`，且**必须带括号 `()`**；清洗切分写 `line.strip().split(',')`（`if line.strip():` 仅用于判断空行）。
- **异常兜底与模块隔离**：
  - `try ... except ValueError ... else ... finally` 精确捕获脏数据行或除零 `ZeroDivisionError`。
  - 工具文件底部加 `if __name__ == "__main__":`，避免被 `import` 时自动运行自测代码。
- **命名避坑**：绝不用 `list`、`sum`、`str`、`strip` 当变量名，也少用 `a`/`b` 等无意义变量名。

---

## 2. Linux 命令行 & Git 备查（Day 3–Day 4）

- **高频看文件与操作命令**：
  - 位置与目录：`pwd`（当前目录）、`ls -la`（看全部文件含隐藏文件）、`mkdir 目录`、`cd 目录`、`cd ..`（退回上一级）
  - 读写与查内容：`touch 文件`、`echo "内容" > 文件`（覆盖）/ `>>`（追加）、`cat`（看全文）、`head -n 5`（前 5 行）、`tail`（末尾）、`grep "词" 文件`（搜关键词）
  - 复制/改名/删除：`cp 原 新`（复制）、`mv 原 新`（移动或改名）、`rm -r 目录`（删目录）
- **相对路径铁律**：Python 按**终端当前工作目录**找文件（不确定先跑 `import os; print(os.getcwd())`）。在 `src/` 下开的 `.ipynb` 读上级 `data/` 须写 `../data/xxx.csv`；在项目根目录用 Git Bash 跑 `python src/xxx.py`（或把 PyCharm 运行配置的工作目录设为项目根目录）时须写 `data/xxx.csv`。
- **Git 维修与忽略**（日常提交可用 VS Code 图形界面）：
  - 查绑定与改绑定：`git remote -v`、`git remote set-url origin 新地址`
  - `.gitignore` 常见忽略：`__pycache__/`、`*.pyc`、`out/`

---

## 3. Pandas 核心写法与高频防坑（Day 6–Day 8）

### 3.1 `pd.read_csv` 参数规则
| 场景 | 正确写法 | 常见踩坑 |
|---|---|---|
| 原文件**没有表头**，自己起列名 | `pd.read_csv(path, header=None, names=['a', 'b'])` | 误写 `header=0` 会静默吞掉第 1 行真数据 |
| 原文件**有旧表头**，想替换列名 | `pd.read_csv(path, header=0, names=['a', 'b'])` | 漏写 `header=0` 会把老表头当第 0 行数据 |
| Tab 分隔文本 | 加 `sep='\t'` | 默认按逗号 `,` 切 |

### 3.2 取列、二维切片与布尔筛选
- **取单列 vs 多列**：`df['col']` 返回 `Series`；`df[['col1', 'col2']]` 返回 `DataFrame`。
- **二维切片固定结构 `[管行 , 管列]`**：
  - `df.loc[1:3, ['brand', 'city']]`：按**标签名**，切片**两边全闭**（含 `3`）。
  - `df.iloc[1:4, [0, 4]]`：按**0 起始整数位置**，切片**左闭右开**（不含 `4`），只认数字不认列名。
  - 单格取值：`df.at[行名, 列名]` / `df.iat[行号, 列号]`。
- **多条件筛选**：使用 **`&`（且）、`|`（或）、`~`（取反）**，每个条件各自用 `(...)` 括起来，且外层必须套 **`df[...]`** 取行；多值匹配用 `df['city'].isin(['上海', '深圳'])`。
- **布尔 `Series` 联动与滑动窗口（Day 7 / Day 9）**：
  - `df.loc[hit, 'frame_id']`：`loc` 左边支持直接放布尔 `Series`（`True` 留 `False` 挡），右边直接点名取列，一步到位。
  - `if hit.any():`（只要有 ≥1 个 `True` 就进 `if`，绝不能直接 `if hit:`）；`hit.all()`（全员都为 `True`）。
  - 连续窗口：`df['is_anomaly'].rolling(2).sum() == 2`（连续 2 行异常）。

### 3.3 缺失值 `NaN` 与常用清洗/统计
- **判空照妖镜**：禁止用 `!= None` / `== None` 比较 `NaN`，必须用 `.notna()` 或 `~列.isna()`；统计每列缺失用 `df.isna().sum()`（默认 `axis=0`）。
- **排序与 Top N**：
  - 多列混合升降序：`df.sort_values(by=['price_wan', 'mileage_km'], ascending=[False, True])`（方法名是 `sort_values`，不是 `sort_index`）。
  - 取前几名：`df.nlargest(3, 'price_wan')[['brand', 'price_wan']]`（注意：`DataFrame.nlargest(n, 数值列)` 才传列名，`Series.nlargest(n)` 不传列名；只看展示列要在后面用 `[['列1', '列2']]` 再切）。
- **改表与去重（Pandas 3.x 不用 `inplace=True`，统一用 `df = ...` 接返回值）**：
  - 删列 / 改名：`df = df.drop(columns=['city'])`、`df = df.rename(columns={'旧': '新'})`
  - 重置乱序行号：`df = df.reset_index(drop=True)`（不加 `drop=True` 会多出旧 `index` 列）
  - 去重与计数：`df['city'].drop_duplicates()`（返回 `Series`）vs `df.drop_duplicates(subset=['city'])`（返回完整行 `DataFrame`）；单个列去重计数 `df['brand'].nunique()`。
  - 链式计算保留小数：`(df['a'] / df['b']).round(2)`（外层必须加括号）。
- **数据分析防误判**：看 `describe()` 时不能只凭 `mean` 与 `50%` 接近就断定“数据平稳”，离散度应分开看两项——**极差（`max - min` 跨度）** 和 **标准差 `std` 相对均值 `mean` 的大小**（不做“极值减标准差”）。

---

## 4. Pandas 进阶读写、清洗、类型转换与变形（Day 11｜043–046 集）

> **Pandas 3.x 铁律**：依然统一用 `df = df.方法(...)` 接返回值，不用 `inplace=True`。

### 4.1 文件读取与写入
| 格式 | 读取写法 | 写入写法（防坑重点） |
|---|---|---|
| **CSV** | `pd.read_csv('data/a.csv')` | `df.to_csv('out/a.csv', index=False, encoding='utf-8-sig')` |
| **Excel** | `pd.read_excel('data/a.xlsx', sheet_name=0)` | `df.to_excel('out/a.xlsx', index=False)`（需装 `openpyxl`） |
| **JSON** | `pd.read_json('data/a.json')` | `df.to_json('out/a.json', orient='records', force_ascii=False)` |

- **两大必加参数**：`index=False`（不把 `0,1,2...` 行号写进文件）；`encoding='utf-8-sig'`（防止 Windows Excel 打开中文变乱码）。

### 4.2 缺失值处理（删 vs 填）
- **删除缺失行 `dropna()`**：
  - `df = df.dropna()`：只要该行有**任意 1 个** `NaN` 就整行删掉。
  - `df = df.dropna(how='all')`：整行**全为空**才删。
  - `df = df.dropna(subset=['speed'])`：只看指定列，这列空才删。
- **填充缺失值 `fillna()` / `ffill()` / `bfill()`**：
  - 统一填固定值：`df = df.fillna(0)`
  - 不同列按字典各填各的：`df = df.fillna({'speed': 0, 'weather': '未知'})`
  - 用均值/中位数填某列：`df['speed'] = df['speed'].fillna(df['speed'].mean())`
  - **前后向填充（新版 Pandas 3.x 写法）**：直接用 **`df['weather'] = df['weather'].ffill()`**（用上一行填）或 **`.bfill()`**（用下一行填），**不要再写已被移除的 `fillna(method='ffill')`**。

### 4.3 重复值检测与删除
- **找重复行**：`df.duplicated(subset=['frame_id'], keep='first')`（返回布尔 `Series`；`keep='first'` 首次不算重复、后面的标 `True`）。
- **删重复行**：`df = df.drop_duplicates(subset=['frame_id'], keep='last').reset_index(drop=True)`
  - `keep='first'` 留第一条；`keep='last'` 留最后一条；`keep=False` 只要重复过的全删。

### 4.4 数据类型转换
- **常规强转 `.astype()`**（数据干净时用）：`df['speed'] = df['speed'].astype(float)` / `int` / `str`（注意：列里有 `'err'` 或 `NaN` 时直接 `.astype(int)` 会报错）。
- **安全转数字 `pd.to_numeric()`（实战首选）**：
  - `df['speed'] = pd.to_numeric(df['speed'], errors='coerce')`
  - `errors='coerce'` 会把 `'err'`、`'-'` 等无法转换的脏字符串自动变成 `NaN`，程序不崩溃，方便接着 `fillna`/`dropna`。
- **转日期时间 `pd.to_datetime()`**：
  - `df['ts'] = pd.to_datetime(df['ts'])`（转完后可用 `df['ts'].dt.hour` 提取小时等）。

### 4.5 数据变形（宽表 ↔ 长表）
| 操作 | 常用写法 | 一句话记忆 |
|---|---|---|
| **行列转置** | `df.T` | 行变列、列变行 |
| **长表变宽表（无重复组合）** | `df.pivot(index='日期', columns='传感器', values='数值')` | 把某列的分类拆成多列；有重复坐标会报错 |
| **透视汇总表（有重复也行）** | `df.pivot_table(index='weather', columns='sensor', values='speed', aggfunc='mean')` | `pivot` 升级版，遇到重复组合自动求均值/计数等 |
| **宽表变长表** | `df.melt(id_vars=['frame_id'], var_name='指标名', value_name='数值')` | 把多个指标列拧成两列（指标名 + 数值） |
| **列表列展开成多行** | `df.explode('tags')` | 一格里有 `['a', 'b']` 时炸开成两行 |


---

## 5. 数据分析标准 6 步流程（SOP｜黑盒挑战与项目通用框架）

> **一句话口诀**：`1. 定问题 → 2. 先验尸 → 3. 按序洗 → 4. 装安检 → 5. 做分析 → 6. 写结论`

### 第 1 步：定业务问题与字段底线（不动代码）
- 分清**核心命根子列**（如 `min_ttc`，缺了绝不能瞎填均值）与**可补救辅助列**（如连续路段 `weather` 可 `.ffill()`，偶发缺测 `speed_kmh` 可填均值）。

### 第 2 步：数据“验尸”摸底（只看不改）
1. 看规模与类型：`df.shape`、`df.head()`、`df.dtypes`（抓出混了脏字符变成 `str/object` 的数值列）。
2. 查主键重复：对比 `len(df)` 与 `df['主键列'].nunique()`。
3. 查缺失分布：`df.isna().sum()`。
4. 查物理极值：转数字后立刻看 `df.describe()`（盯死 `min`/`max`，抓负车速、超高极值、负 TTC）。
5. **终端防折叠全列显示**（列多被显示成 `...` 时，写在 `import pandas as pd` 下方）：
   ```python
   pd.set_option('display.max_columns', None)   # 显示全部列，不打省略号 ...
   pd.set_option('display.width', 1000)         # 放宽行宽，防止一行拆成好几段换行
   pd.set_option('display.float_format', '{:,.2f}'.format)  # 普通小数+千分位逗号，防百万级大数漏看 0
   ```

### 第 3 步：按固定 5 小步顺序清洗（严禁颠倒）
1. **按主键去重**：`df = df.drop_duplicates(subset=['frame_id'], keep='last')`（绝不漏 `subset`）。
2. **安全转类型**：`pd.to_numeric(..., errors='coerce')` / `pd.to_datetime(...)`。
3. **挡物理异常且保住待填 `NaN`**：
   - 写法 A（整行踢掉物理异常，放行 `NaN`）：`df = df[df['col'].isna() | ((df['col'] >= 下限) & (df['col'] <= 上限))]`
   - 写法 B（异常格打成 `NaN` 统一补）：`df.loc[(df['col'] < 下限) | (df['col'] > 上限), 'col'] = None`
4. **先删必删关键空行**：`df = df.dropna(subset=['min_ttc'])`（必须在均值填充前做，防脏行污染均值）。
5. **再填可救空值 + 重置索引**：`.fillna(均值)` / `.ffill()` → `df_clean = df.reset_index(drop=True)`；全程打印各步行数变化（如 `240 → 225 → 208`）。

### 第 4 步：出厂质检门（`assert` 卡在 `df_clean` 与 `to_csv` 之间）
```python
assert df_clean['frame_id'].is_unique, "主键仍有重复！"
assert df_clean.isna().sum().sum() == 0, "整表仍有空值！"
assert (df_clean[['min_ttc', 'speed_kmh']] >= 0).all().all(), "存在负值脏数据！"  # 多列用 .all().all()，绝不写 .sum().all()
```
- 过门后 `df_clean.to_csv(..., index=False, encoding='utf-8-sig')` 落盘；**后续分析统一只用 `df_clean`，绝不混用老 `df`**。

### 第 5 步：算指标、拆维度、挖异常
- **整体分布**：`describe()`（极差 `max-min` + `std` 占 `mean` 比例）。
- **重点/高危筛选**：`df_clean[(条件1) & (条件2)]` → 按业务危险度 `sort_values` → `head(5)`（必盯终端 `Warning` 与 `len()` 防空表）。
- **时序连续事件**：**必须在按时间/帧序升序的全量表 `df_clean` 上**跑 `rolling()`，严禁在筛后或乱序子表上算。
- **多车分车滑窗（`groupby` + `rolling`）**：先按 `['car_id', 'timestamp']` 升序排好并重置索引，再用 `.reset_index(level=0, drop=True)` 剥掉多出来的分组索引贴回原表：
  ```python
  df = df.sort_values(['car_id', 'timestamp'], ascending=True).reset_index(drop=True)
  df['roll3_speed'] = df.groupby('car_id')['ego_speed'].rolling(3).mean().reset_index(level=0, drop=True)
  ```
- **分组对比**：`pivot_table` / `groupby` 按业务维度交叉定位问题源头。

### 第 6 步：写 3 句带数字的人话结论（交付前对表核对 5 秒防看串行）
1. **现状/异常是什么**（附样本量、波动度、高危条数）；
2. **哪类切片最突出**（附交叉对比具体差值）；
3. **下一步优先排查什么**（给出可落地业务/工程动作）。

---

## 6. Pandas 分箱、时间处理与分组聚合（Day 12｜047–052 集）

### 6.1 数据分箱：`pd.cut`（指定边界） vs `pd.qcut`（等频均分）
- **按固定业务边界分箱（最常用）**：
  ```python
  df['speed_level'] = pd.cut(
      df['speed_kmh'],
      bins=[0, 40, 80, 150],
      labels=['低速', '中速', '高速']
  )
  ```
- **按人数/条数等分分箱**：`pd.qcut(df['speed_kmh'], q=4, labels=['Q1', 'Q2', 'Q3', 'Q4'])`
- **高频防坑**：
  - `pd.cut` 默认 **左开右闭 `(a, b]`**（例如 `0` 不在 `(0, 40]` 内会变成 `NaN`）；需要包含最小值时加 `include_lowest=True`（或把左边界放宽一点如 `-1`）；想改为左闭右开 `[a, b)` 加 `right=False`。
  - `bins` 有 $n+1$ 个数，对应的 `labels` 必须正好是 $n$ 个标签。

### 6.2 时间数据处理：`pd.to_datetime` 与 `.dt`
- **转时间格式（必须先转才能用 `.dt`）**：
  `df['event_time'] = pd.to_datetime(df['event_time'])`
- **常用 `.dt` 部件提取**：
  - `.dt.year` / `.dt.month` / `.dt.day` / `.dt.hour` / `.dt.minute`
  - `.dt.day_of_week`（星期几：`0` 是周一，`6` 是周日；Pandas 3.x+ 推荐写带下划线的 `day_of_week`，旧写法 `dayofweek` 会有警告）
  - `.dt.date`（只保留日期部分）
- **按时间段汇总 `resample`（需先把时间列设成索引）**：
  `df.set_index('event_time').resample('1h')['speed_kmh'].mean()`

### 6.3 分组聚合：`groupby` + `.agg()`
- **单指标简写**：
  `df.groupby('weather', as_index=False)['min_ttc'].mean()`
- **多指标命名聚合（实战首选，直接起好中文/英文列名）**：
  ```python
  summary = df.groupby(['weather', 'speed_level'], as_index=False, observed=False).agg(
      样本数=('event_id', 'count'),
      接管次数=('is_takeover', 'sum'),
      平均TTC=('min_ttc', 'mean')
  )
  summary['平均TTC'] = summary['平均TTC'].round(2)
  ```
- **常用聚合名**：`'count'`（非空个数）、`'size'`（含空总行数）、`'sum'`、`'mean'`、`'min'`、`'max'`、`'nunique'`（去重计数）。
- **两大防坑点**：
  1. **记得保住分组列为普通列**：加 `as_index=False`（或末尾接 `.reset_index()`），否则分组列会变成左侧索引，后面不方便直接筛选/画图。
  2. **分箱列参与 `groupby`**：显式传 `observed=False`（保留空组合）或 `observed=True`（只保留有数据的组合），可避免部分 Pandas 版本的 `FutureWarning`。

### 6.4 多表拼接与合并：`concat` 与 `merge`（Day 12 补充｜衔接 SQL `JOIN`）
- **`pd.concat()`（同结构表上下硬叠）**：
  ```python
  df_all = pd.concat([df_part1, df_part2], ignore_index=True)
  ```
  - **必加 `ignore_index=True`**：否则拼接后行号会出现 `0,1,2,0,1,2` 重复索引。
- **`pd.merge()`（按共同暗号横着对表）**：
  ```python
  merged = pd.merge(df_main, df_info, on='car_id', how='left')
  ```
  - **`how=` 4 种常见方式**：
    - `'inner'`（默认）：只留**两边都对得上**的行（对不上直接丢）。
    - `'left'`（**最常用**）：**左表全保留**，右边查不到的格子自动填 `NaN`。
    - `'right'`：右表全保留；`'outer'`：两边全保留。
  - **两表暗号列名不同时**：改用 `left_on='左表列名', right_on='右表列名'`。
  - **防行暴涨防坑**：`merge` 前确认右边维表的暗号列**没有重复值**（不然会 1 变多把主表行数撑爆），可在合并前后 `assert len(merged) == len(df_main)` 验行数。

---

## 7. 智驾数据评测高频业务指标白话速查（写业务结论必看）

| 字段名 | 大白话是什么意思 | 越大越好还是越小越好？ | 实战警戒线（怎么下结论） |
|---|---|---|---|
| **接管 (`takeover`)** | 自动驾驶搞不定或快出事，人类安全员**抢方向盘/踩刹车接手** | **越小越好（理想 0）** | 别只看次数，必须算**接管率 = 接管次数 ÷ 样本数**（比如 5 条接管 5 次 = 100% 不可用） |
| **TTC (`min_ttc`)** | *Time To Collision*：**不踩刹车还有几秒撞上去** | **越大越安全（越小越危险）** | `> 2.5s` 较从容；`< 1.2s` 危险；**`< 0.6s`** 极高危贴脸险情 |
| **AEB (`is_aeb`)** | 自动紧急刹车（系统快撞时替人狠踩一脚死刹车） | **越少越好** | 触发就说明已经贴到碰撞边缘（舒适性差或高危） |
| **速度 / 时段组合** | 不同天气、速度区间、早晚高峰的交叉切片 | 找**高接管率 + 低 TTC** 的组合 | 把最差的 1–2 个切片挑出来当“下一步排查重点” |

---

## 8. Matplotlib 数据可视化全解（Day 13–14｜053–060 集）

> **一句话心智模型**：`import matplotlib.pyplot as plt` 里的 **`plt` 是整个画图工具箱**（不是“折线图”）。每次画图固定 4 步：**① 铺画纸 (`figure` / `subplots`) → ② 画图形 → ③ 贴标签与辅助线 → ④ 先保存再关闭 (`savefig` → `close`)**。

---

### 8.1 按分析目的选图总览表（做图前先问“我想回答什么问题”）

| 分析目的（你想看什么） | 首选图表 | 函数 | 典型输入数据与一句话口诀 |
|---|---|---|---|
| **1. 看趋势**（随时间/顺序变化） | 折线图 | `plt.plot(x, y)` | X 为时间/有序刻度，Y 为指标值；看涨跌拐点 |
| **2. 比大小**（少数分类对比） | 竖向柱状图 | `plt.bar(x, height)` | 2～6 个短名字分类（如晴/雨/雾），柱间有缝 |
| **3. 排高低**（分类多 / 名字长） | 横向条形图 | `plt.barh(y, width)` | >5 分类或长名字（品牌/路段）；**用 `height=` + `ascending=True`** |
| **4. 看占比**（总体构成比例） | 饼图 | `plt.pie(sizes, labels=...)` | ≤5～6 个分类；**先聚合传数字**，标签用 **`.tolist()`** |
| **5. 看分布**（单列数字扎堆哪段） | 直方图 | `plt.hist(x, bins=...)` | **一列原始连续数字**自动切区间数人数（柱紧挨） |
| **6. 抓异常**（中位数与离群极值） | 箱线图 | `plt.boxplot(列表, tick_labels=...)` | 对比多组离散度/极值；**3.11+ 版本必用 `tick_labels=`** |
| **7. 看关系**（两列连续数值相关性） | 散点图 | `plt.scatter(x, y)` | X 与 Y 都是连续数字（如车速 vs TTC）；抓趋势与角落离群点 |
| **8. 做看板**（多图拼在同一页） | 多子图拼版 | `fig, axes = plt.subplots(行, 列)` | 把多张关联图拼成一页；格子设标题要加 **`set_`** |

---

### 8.2 全局起手式与画布生命周期（必背骨架）

```python
import os
import matplotlib.pyplot as plt

# 1. 全局防中文乱码 & 负号变方块（放在文件最顶部，写一次管全篇）
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']  # 优先黑体，没有就用微软雅黑
plt.rcParams['axes.unicode_minus'] = False                       # 解决坐标轴负号 '-' 显示成方块的问题

os.makedirs('out', exist_ok=True)  # 自动确保输出文件夹存在，防报错

# 2. 铺一张新画纸：宽 10 英寸、高 6 英寸（比例 10:6 最适合放报告/PPT）
plt.figure(figsize=(10, 6))

# 3. ... 中间放具体画图与装饰代码 ...

# 4. 收尾三连（顺序千万不能反！）
plt.tight_layout()                      # 自动挤一挤四周边距，防止中文标题/刻度被裁掉一半
plt.savefig('out/chart.png', dpi=150)   # 保存高清图片（dpi=150~300，越高越清晰；必须写在 show 之前！）
plt.close()                             # 关掉当前画纸释放内存（脚本批跑多张图时，用 close 代替 show）
```

- **常见装饰函数速查（放在第 2 步之后、第 4 步之前）**：
  - `plt.title('大标题', fontsize=14)`：图表标题（子图对象用 `ax.set_title(...)`）。
  - `plt.xlabel('X 轴名')` / `plt.ylabel('Y 轴名')`：轴名称，**数值列建议顺手写单位**（如 `'接管率 (%)'`、`'车速 (km/h)'`）。
  - `plt.xticks(刻度列表, rotation=30)`：手动指定刻度；文字太挤加 `rotation=30` 倾斜（如传 `summary['hour']` 防出现 `7.5` 点）。
  - `plt.xlim(最小值, 最大值)` / `plt.ylim(最小值, 最大值)`：拉宽坐标轴范围（常用于给柱顶/柱尾数字留 15% 空白）。
  - `plt.grid(True, axis='y', linestyle='--', alpha=0.5)`：加虚线网格（`axis='y'` 只画横线，`'x'` 只画竖线，`True` 全画）。
  - `plt.legend(loc='best')`：显示图例（**前提是画图时传了 `label='名字'`**）。

---

### 8.3 七大图表分类详解（按业务用途归类）

#### 一、趋势类：1）折线图 `plt.plot(x, y)`
- **高频参数**：`marker='o'`（数据点标圆点，也可 `'s'`/`'^'`）、`linestyle='-'`（`'-'` 实线/`'--'` 虚线）、`linewidth=2`、`color='tab:blue'`、`label='10月'`。
- **双线对比 + 逐点标数字模板**（折线图不能用 `bar_label`，用 `zip` + `plt.text`；`bbox` 加白底防陡线穿字；谷底被上方线挡住可改 `yi - 0.8, va='top'` 标下方）：
  ```python
  plt.figure(figsize=(10, 6))
  plt.plot(s_oct['hour'], s_oct['接管率'], marker='o', linewidth=2, color='tab:blue', label='10月')
  plt.plot(s_nov['hour'], s_nov['接管率'], marker='s', linestyle='--', linewidth=2, color='tab:orange', label='11月')

  # 逐点标数字（以单线或其中一条线为例）
  for xi, yi in zip(s_oct['hour'], s_oct['接管率']):
      plt.text(
          xi, yi + 0.8, f'{yi:.1f}%',
          ha='center', va='bottom', fontsize=9,
          bbox=dict(facecolor='white', edgecolor='none', alpha=0.85, pad=1)
      )

  plt.ylim(0, s_oct['接管率'].max() * 1.15)  # 顶部留白防数字顶到天花板
  plt.title('10月 vs 11月各时段接管率对比')
  plt.xlabel('时段 (小时)')
  plt.ylabel('接管率 (%)')
  plt.xticks(s_oct['hour'])
  plt.grid(True, linestyle='--', alpha=0.5)
  plt.legend()
  plt.tight_layout()
  plt.savefig('out/trend.png', dpi=150)
  plt.close()
  ```

#### 二、对比排名类：2）竖向柱状图 `plt.bar` & 3）横向条形图 `plt.barh`
- **竖向柱状图 `plt.bar(x, height)`**（2～6 个短名字分类；粗细用 `width=0.5`，描边用 `edgecolor='black'`）：
  ```python
  plt.figure(figsize=(8, 5))
  bars = plt.bar(summary['weather'], summary['接管率'], width=0.5, color='steelblue')
  plt.bar_label(bars, fmt='%.1f%%', padding=3)       # 数字标在柱顶，padding=3 留 3 像素缝
  plt.ylim(0, summary['接管率'].max() * 1.15)        # 顶部留 15% 空白防截断
  plt.title('不同天气接管率 (%)')
  plt.xlabel('天气')
  plt.ylabel('接管率 (%)')
  plt.grid(axis='y', linestyle='--', alpha=0.5)
  plt.tight_layout()
  plt.savefig('out/weather_bar.png', dpi=150)
  plt.close()
  ```
- **横向条形图 `plt.barh(y, width)`**（分类多 / 名字长 / 做排名；**三大必记差异**：① 粗细改用 **`height=0.5`**；② **`barh` 从下往上画**，想让最大值排最顶上须用 **`ascending=True`**；③ `xlabel`/`ylabel` 和 `grid(axis='x')` 跟着调转）：
  ```python
  summary = summary.sort_values('接管率', ascending=True).reset_index(drop=True)

  plt.figure(figsize=(10, 6))
  bars = plt.barh(summary['brand'], summary['接管率'], height=0.5, color='coral')
  plt.bar_label(bars, fmt='%.1f%%', padding=3)        # 数字贴在横条最右端
  plt.xlim(0, summary['接管率'].max() * 1.15)         # 右侧留 15% 空白防截断
  plt.title('各品牌接管率排名 (%)')
  plt.xlabel('接管率 (%)')
  plt.ylabel('汽车品牌')
  plt.grid(axis='x', linestyle='--', alpha=0.5)
  plt.tight_layout()
  plt.savefig('out/brand_barh.png', dpi=150)
  plt.close()
  ```
  *(注：`fmt` 常用格式：`'%.0f'` 整数、`'%.1f'` 1 位小数、`'%.2f'` 2 位小数、`'%.1f%%'` 带百分号。)*

#### 三、结构占比类：4）饼图 `plt.pie(sizes, labels=...)`
- **两大铁律**：① 第 1 个参数必须是**聚合后的数字**，绝不能直接塞原始文本列；② `labels=` 必须从同一张 `summary` 表动态取出并转 **`.tolist()`**，防错位和静态红线。
  ```python
  summary = df_clean.groupby('hw_version', as_index=False).agg(样本数=('trip_id', 'count'))

  plt.figure(figsize=(7, 7))
  plt.pie(
      summary['样本数'],
      labels=summary['hw_version'].tolist(),  # 动态取标签 + .tolist() 防红线
      autopct='%.1f%%',                       # 扇区标 1 位小数百分比
      startangle=90,                          # 从正上方 12 点钟位置起画
      shadow=False                            # 正式报告一般 False 更清爽
  )
  plt.title('各硬件版本样本占比')
  plt.axis('equal')                           # 强制正圆，防压扁成椭圆
  plt.tight_layout()
  plt.savefig('out/hw_pie.png', dpi=150)
  plt.close()
  ```
  *(小技巧：突出某一块可用 `explode=[0, 0.08, 0, 0]` 把对应扇区往外拽。)*

#### 四、分布与异常类：5）直方图 `plt.hist` & 6）箱线图 `plt.boxplot`
- **直方图 `plt.hist(x, bins=...)`**（和 `bar` 的区别：`bar` 给文字分类比大小，`hist` 把**一列连续数字**切成区间数人数，柱子紧挨；`bins=10` 或传边界列表 `[0, 30, 60, 90, 150]`，必加 `edgecolor='black'`）：
  ```python
  plt.figure(figsize=(8, 5))
  plt.hist(df['speed_kmh'], bins=10, color='steelblue', edgecolor='black', alpha=0.8)
  plt.title('路测车速分布直方图')
  plt.xlabel('车速 (km/h)')
  plt.ylabel('行程数 (条)')
  plt.grid(axis='y', linestyle='--', alpha=0.4)
  plt.tight_layout()
  plt.savefig('out/speed_hist.png', dpi=150)
  plt.close()
  ```
- **箱线图 `plt.boxplot(数据列表, tick_labels=...)`**（中间横线=中位数，盒子=中间 50% 数据宽窄，须外圆点=离群异常值；**⚠️ 本机 Matplotlib 3.11+ 必须写 `tick_labels=`，旧版 `labels=` 会报 `TypeError`**）：
  ```python
  groups = [
      df[df['is_takeover'] == 0]['min_ttc'],
      df[df['is_takeover'] == 1]['min_ttc']
  ]
  plt.figure(figsize=(7, 5))
  plt.boxplot(groups, tick_labels=['未接管', '发生接管'], widths=0.4)
  plt.title('接管 vs 未接管样本的 min_ttc 分布')
  plt.ylabel('min_ttc (s)')
  plt.grid(axis='y', linestyle='--', alpha=0.4)
  plt.tight_layout()
  plt.savefig('out/ttc_boxplot.png', dpi=150)
  plt.close()
  ```

#### 五、关系类：7）散点图 `plt.scatter(x, y)`
- **什么时候用**：X 和 Y 都是连续数值，看相关性与异常离群点；常用参数 `s=40`（点大小）、`alpha=0.6`（半透明防重叠扎堆）、`c='steelblue'`（颜色）。
  ```python
  normal = df[df['is_takeover'] == 0]
  takeover = df[df['is_takeover'] == 1]

  plt.figure(figsize=(8, 5))
  plt.scatter(normal['speed_kmh'], normal['min_ttc'], s=30, alpha=0.5, c='steelblue', label='未接管')
  plt.scatter(takeover['speed_kmh'], takeover['min_ttc'], s=45, alpha=0.8, c='crimson', label='发生接管')
  plt.title('车速 vs 最小碰撞时间 (TTC) 分布')
  plt.xlabel('车速 (km/h)')
  plt.ylabel('min_ttc (s)')
  plt.grid(True, linestyle='--', alpha=0.4)
  plt.legend()
  plt.tight_layout()
  plt.savefig('out/speed_ttc_scatter.png', dpi=150)
  plt.close()
  ```

---

### 8.4 多子图拼版 `fig, axes = plt.subplots(行, 列)`
- **核心差异（必记）**：单图用 `plt.title(...)`；拿到子图格子 `ax = axes[0]`（2×2 时用 `axes[行, 列]`）后，设标题和轴名**全要加 `set_`** → `ax.set_title(...)`、`ax.set_xlabel(...)`、`ax.set_ylabel(...)`；整张大图总标题用 `fig.suptitle(...)`。
  ```python
  fig, axes = plt.subplots(1, 2, figsize=(12, 5))  # 1 行 2 列

  # 左图：axes[0]
  axes[0].hist(df['speed_kmh'], bins=10, color='steelblue', edgecolor='black')
  axes[0].set_title('车速分布直方图')
  axes[0].set_xlabel('车速 (km/h)')
  axes[0].set_ylabel('行程数')
  axes[0].grid(axis='y', linestyle='--', alpha=0.4)

  # 右图：axes[1]
  axes[1].scatter(df['speed_kmh'], df['min_ttc'], s=25, alpha=0.6, c='coral')
  axes[1].set_title('车速 vs min_ttc 散点图')
  axes[1].set_xlabel('车速 (km/h)')
  axes[1].set_ylabel('min_ttc (s)')
  axes[1].grid(True, linestyle='--', alpha=0.4)

  fig.suptitle('智驾车速与危险距离概览', fontsize=14)
  plt.tight_layout()
  plt.savefig('out/dashboard.png', dpi=150)
  plt.close()
  ```
  *(注：`plt.subplot(2, 2, 1)` 旧式切格法能看懂即可，写项目统一推荐 `fig, axes = plt.subplots(...)`。)*

---

### 8.5 实战避坑检查表（7 条）
1. **导出是全白图** → 检查 `plt.savefig(...)` 有没有写在 `plt.show()` 后面（`show()` 会清空画布）。
2. **两张图的线叠在一张图上** → 画下一张图前忘了写 `plt.figure(...)` 或上一张忘写 `plt.close()`。
3. **文字被图片边缘裁掉一半** → 保存前漏了 `plt.tight_layout()`，或柱顶/柱尾标数字后忘用 `ylim`/`xlim` 留 15% 余量。
4. **单系列图还硬加图例** → 只有 1 组柱子/横条且标题已写清指标时，**不要**加 `label=` 和 `plt.legend()`。
5. **传给画图函数报 KeyError** → `groupby` 时忘了写 `as_index=False`，分组列跑去当索引了。
6. **箱线图报 `unexpected keyword argument 'labels'`** → 本机 Matplotlib 3.11+ 必须改写 `tick_labels=`。
7. **子图写 `axes[0].title(...)` 报错** → 子图对象必须用 `set_title(...)`、`set_xlabel(...)`、`set_ylabel(...)`。

---

## 9. SQL 全景速查手册（Day 18–Day 19｜SQL 之母全通关版）

> **快速导航**：[9.1 单表基础](#91-单表基础查询与筛选) ｜ [9.2 聚合分组与条件分支](#92-聚合分组与条件分支) ｜ [9.3 多表连接与拼表](#93-多表连接join与竖向拼表union) ｜ [9.4 子查询与 SELECT 1](#94-子查询4-种套娃用法--何时写-select-1) ｜ [9.5 窗口函数](#95-窗口函数入门row_number--lag--lead) ｜ [9.6 报错排雷总表](#96-sql-作用域与报错排雷速查表8-条)  
> **书写顺序（死背一条）**：`SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY → LIMIT`  
> **底层执行顺序（解释一切报错）**：`FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT`（所以 `WHERE` 里**看不见** `SELECT` 刚算的别名/聚合/窗口号，而 `ORDER BY` **看得见**！）

---

### 9.1 单表基础查询与筛选

| 你想干什么 | Pandas 写法 | SQL 写法 |
|---|---|---|
| 看整张表 | `df` | `SELECT * FROM student;` |
| 只选几列 + 改名 | `df[['name', 'score']]` | `SELECT name, score AS 分数 FROM student;` |
| 按条件筛行 | `df[df['age'] == 18]` | `SELECT * FROM student WHERE age = 18;`（**单等号 `=`**） |
| 复合条件 | `(条件1) & (条件2)` / `\|` | `WHERE 条件1 AND 条件2` / `OR`（混用给 `OR` 加括号） |
| 列表匹配 | `df['city'].isin(['A', 'B'])` | `WHERE city IN ('A', 'B')` |
| 区间筛选 | `(x >= 60) & (x <= 80)` | `WHERE score BETWEEN 60 AND 80`（**含两端**） |
| 判空 / 非空 | `df['col'].isna()` / `.notna()` | `WHERE col IS NULL` / `WHERE col IS NOT NULL` |
| 模糊匹配 | `.str.contains('王')` | `WHERE name LIKE '%王%'`（`%` 任意多字，`_` 恰好 1 字） |
| 去重 | `df['class'].drop_duplicates()` | `SELECT DISTINCT class FROM student;` |
| 排序 | `.sort_values('score', ascending=False)` | `ORDER BY score DESC`（升序 `ASC` 可省略，降序 `DESC`） |
| 取前 N 条 | `.head(5)` | `LIMIT 5`（跳过前 3 条取 5 条：`LIMIT 5 OFFSET 3`） |

- **单表必防 4 个点**：
  1. **判等用单等号 `=`**：SQL 里没有 `==`；字符串统一用**单引号 `'...'`**。
  2. **判空严禁写 `= NULL`**：只能写 `IS NULL` 或 `IS NOT NULL`。
  3. **`AND` 优先级高于 `OR`**：同时出现时务必给 `OR` 套括号 `WHERE (a = 1 OR a = 2) AND b > 0`。
  4. **`WHERE` 多个条件用 `AND`/`OR` 连接**：绝不能像 `SELECT` 那样用逗号 `,` 隔开。

---

### 9.2 聚合、分组与条件分支

| 你想干什么 | Pandas 写法 | SQL 写法 |
|---|---|---|
| 算行数 / 非空数 / 去重数 | `len(df)` / `.count()` / `.nunique()` | `COUNT(*)` / `COUNT(col)` / `COUNT(DISTINCT col)` |
| 求和 / 均值 / 最值 | `.sum()` / `.mean()` / `.max()` / `.min()` | `SUM(col)` / `AVG(col)` / `MAX(col)` / `MIN(col)` |
| 分组聚合 | `df.groupby('weather').agg(...)` | `SELECT weather, AVG(ego_speed) FROM road_frames GROUP BY weather;` |
| 先筛行再分组 | 先 `df[条件]` 再 `.groupby()` | `WHERE 原始行条件` 写在 `GROUP BY` 前面 |
| 分组后再筛组 | 先 `.groupby()` 再 `summary[条件]` | `HAVING 聚合条件` 写在 `GROUP BY` 后面（如 `HAVING COUNT(*) >= 10`） |
| 条件打标签（类似 `pd.cut`） | `pd.cut(...)` / `np.where(...)` | `CASE WHEN speed < 40 THEN '低速' WHEN speed <= 80 THEN '中速' ELSE '高速' END AS 档位` |

- **聚合必防 4 大硬坑**：
  1. **`WHERE` vs `HAVING`**：`WHERE` 在分组**前**筛原始行（**严禁**写 `COUNT/SUM/AVG`）；`HAVING` 在分组**后**筛统计结果（专门写 `HAVING AVG(score) > 80`）。
  2. **`COUNT(*)` vs `COUNT(列名)`**：`COUNT(*)` 与 `COUNT(1)` 数总行数（**含 `NULL`**）；`COUNT(列名)` 只数该列**非空**行数；`AVG/SUM` 也默认跳过 `NULL`。
  3. **`SELECT` 列的合法性铁律**：写了 `GROUP BY 列A` 后，`SELECT` 里**只能放两种东西**：① `GROUP BY` 里出现过的列；② 套了聚合函数的列（如 `AVG(列B)`）。
  4. **`CASE WHEN` 放 `SELECT` 且别忘 `END`**：每个 `CASE WHEN ... THEN ... ELSE ... END` 是生成新列，写在 `SELECT` 列表里（别忘前面加逗号）。

---

### 9.3 多表连接（`JOIN`）与竖向拼表（`UNION`）

> **核心直觉**：`JOIN` 就是 Pandas 的 `pd.merge`（横着把多张表拼宽）；`UNION` 就是 `pd.concat`（竖着把多张表拼长）。

| 你想干什么 | Pandas 写法 | SQL 写法 |
|---|---|---|
| 内连接（两边都有才留） | `pd.merge(a, b, on='id', how='inner')` | `FROM a INNER JOIN b ON a.id = b.id` |
| 左连接（左表全留，右表配不上填 `NULL`） | `pd.merge(a, b, on='id', how='left')` | `FROM a LEFT JOIN b ON a.id = b.id` |
| 竖着拼表（保留全部 / 去重） | `pd.concat([df1, df2])` | `SELECT ... UNION ALL SELECT ...`（去重用 `UNION`） |

#### 具体小例子看懂 `INNER JOIN` vs `LEFT JOIN`
左表 `students` 有 3 人：`张三(1班)`、`李四(2班)`、`王五(9班)`；右表 `classes` 只有 2 个班：`1班=一班`、`2班=二班`（没有 9 班）：
```sql
SELECT a.name, a.class_id, b.class_name
FROM students AS a
LEFT JOIN classes AS b
  ON a.class_id = b.class_id;
```
- **`LEFT JOIN`**：左表 3 人全保留，王五的 `b.class_name` 填 **`NULL`**（共 3 行）。
- **`INNER JOIN`**：王五在右表找不到 `9班`，整行直接被丢掉（只剩张三、李四 2 行）。

#### `JOIN` 必防 4 大硬坑（含脏维表防行暴涨实战）
1. **同名列必带表前缀**：两张表都有 `car_id` 时，`SELECT` 和 `ON` 里必须写成 **`a.car_id`**、**`b.car_id`**，否则报列歧义错。
2. **`LEFT JOIN` 的右表过滤别乱放 `WHERE`**：
   - ❌ 错写法：`LEFT JOIN classes AS b ON a.class_id = b.class_id WHERE b.class_name = '一班'` → 会把 `NULL` 行全删掉，**悄悄退化成 `INNER JOIN`**。
   - ✅ 对写法：只拼右表部分行时，把条件写进 `ON`（`ON a.class_id = b.class_id AND b.class_name = '一班'`）。
3. **右表主键不唯一会导致行数暴涨**：SQL 的 `LEFT JOIN` **不会自动去重**！连表前先跑体检 SQL 查右表有没有重复键：
   ```sql
   SELECT car_id, COUNT(*) AS cnt
   FROM raw_car_cfg
   GROUP BY car_id
   HAVING COUNT(*) > 1;
   ```
4. **面对未清洗的脏维表，用子查询就地洗净去重再 `LEFT JOIN`**：
   ```sql
   FROM road_frames AS a
   LEFT JOIN (
       SELECT DISTINCT UPPER(TRIM(car_id)) AS car_id, hw_version, city
       FROM raw_car_cfg
   ) AS b
     ON a.car_id = b.car_id
   ```
   *(若同一 `car_id` 其他列值冲突导致 `DISTINCT` 压不掉，则改用 `ROW_NUMBER() OVER (PARTITION BY ...)` 取 `rn = 1` 再连。)*

#### `UNION ALL` vs `UNION`（竖着上下叠表）
```sql
SELECT order_id, amount FROM orders_nov
UNION ALL
SELECT order_id, amount FROM orders_dec;
```
- **`UNION ALL`**：直接上下拼接，**不去重、速度快（工程优先用它）**；`UNION` 会顺带全表去重（两段列数须相同）。

---

### 9.4 子查询（4 种套娃用法 + 何时写 `SELECT 1`）

> **核心直觉**：子查询就是把小括号里的 `(SELECT ...)` 当成**一个数值、一份名单、一个真假开关，或者一张临时表**，塞进外层 SQL 里接着用。

假设有员工表 `employees(emp_id, name, dept_id, salary)`、部门表 `departments(dept_id, dept_name)`、奖金表 `bonus(emp_id, amount)`：

#### 用法 1：标量子查询（吐出 **1 个单值**，放在 `WHERE` 比较）
```sql
-- 找出工资高于全公司平均工资的员工（对应 Pandas: df[df['salary'] > df['salary'].mean()]）
SELECT name, salary
FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);
```
> **不能写 `SELECT 1`**：外层需要拿具体的“平均工资”作比较。

#### 用法 2：`IN` 列表子查询（吐出 **1 列名单**，放在 `WHERE ... IN`）
```sql
-- 找出所有研发部员工（对应 Pandas: df[df['dept_id'].isin(rd_ids)]）
SELECT name, dept_id
FROM employees
WHERE dept_id IN (
    SELECT dept_id
    FROM departments
    WHERE dept_name = '研发部'
);
```
> **两条硬规定**：① 里外两列必须是同一种编号（`dept_id IN (SELECT dept_id ...)`，绝不能外面写 `dept_id` 里面写 `SELECT dept_name`）；② **不能写 `SELECT 1`**。

#### 用法 3：`EXISTS` / `NOT EXISTS`（只问“有或没有”，**`SELECT 1` 唯一主场**）
```sql
-- 找出“从来没领过奖金”的员工
SELECT e.emp_id, e.name
FROM employees AS e
WHERE NOT EXISTS (
    SELECT 1
    FROM bonus AS b
    WHERE b.emp_id = e.emp_id
);
```
- **运行逻辑**：从 `employees` 拿第 1 个人，代入子查询查 `bonus` 里有没有 `b.emp_id = e.emp_id`——找到 ≥1 行就亮绿灯（`EXISTS` 真、`NOT EXISTS` 假），找到 0 行则相反。
- **为什么写 `SELECT 1`**：`EXISTS` 只关心“有没有查到行”，不取任何列的值，写 `1` 纯粹是语法占位符。

#### 重点对比：`IN` / `NOT IN` vs `EXISTS` / `NOT EXISTS`（底层逻辑与致命 `NULL` 坑）

| 维度 | `IN` / `NOT IN` | `EXISTS` / `NOT EXISTS` |
|---|---|---|
| **底层执行顺序** | **先算内层**吐出一整份单列名单，外层逐行拿去和名单做 `=` / `!=` 逐一比对 | **先取外层 1 行**代入内层“探路”，只要撞见**第 1 条**匹配记录就立刻短路停手 |
| **匹配判断依据** | 靠具体列值比较（要求里外列类型与业务含义一致） | 只看子查询**返回 ≥1 行（真）还是 0 行（假）**，不关心具体值（故写 `SELECT 1`） |
| **遇到 `NULL` 的表现** | `IN` 忽略 `NULL`；**`NOT IN` 只要名单里混进哪怕 1 个 `NULL`，整条查询直接全灭返回 0 行！** | **完全免疫 `NULL`**（副表里的 `NULL` 行匹配不到就自动跳过，不影响其他行判断） |
| **多列/多条件关联** | 较别扭（标准 SQL 主要单列匹配） | **天然支持**（内层 `WHERE` 可随便加 `AND b.status = 'OK'` 等多条件） |

- **拆穿 `NOT IN` 遇 `NULL` 全归零的底层原理（不是“漏掉空值后面的”，是全军覆没！）**：
  - 假设 `bonus` 表查出的 `emp_id` 名单是 `('E01', NULL)`，外层来校验员工 `'E02'`：
  - SQL 底层把 `emp_id NOT IN ('E01', NULL)` 展开成：**`emp_id != 'E01' AND emp_id != NULL`**；
  - 代入 `'E02'`：`'E02' != 'E01'` 是 `TRUE`，但 `'E02' != NULL` 在 SQL 三值逻辑里永远是 **`UNKNOWN`（未知）**；
  - `TRUE AND UNKNOWN = UNKNOWN`，而 `WHERE` 只放行 `TRUE` —— **不管 `NULL` 排第 1 个还是最后 1 个，所有外层行全都被挡在门外，结果直接 0 行！**
  - 换成 `NOT EXISTS (SELECT 1 FROM bonus b WHERE b.emp_id = e.emp_id)`：代入 `'E02'`，跟 `'E01'` 不等、跟 `NULL` 算没匹配上 → 内层返回 **0 行** → `NOT EXISTS` 稳稳判 `TRUE` 放行 `'E02'`。
- **实战选型铁律**：
  1. **正向筛“在名单里”**：简单单列名单用 `IN` 直观简洁；多条件关联或副表极大时优先用 `EXISTS`。
  2. **反向排除“不在名单里 / 没发生过”**：**一律优先用 `NOT EXISTS`（工程禁裸写 `NOT IN`）**；若万不得已用 `NOT IN`，内层必须硬加 `WHERE 键 IS NOT NULL`。

#### 用法 4：派生表子查询 `FROM (...) AS t`（把上一步结果当成**一张临时表**再筛）
```sql
SELECT t.dept_id, t.avg_sal
FROM (
    SELECT dept_id, AVG(salary) AS avg_sal
    FROM employees
    GROUP BY dept_id
) AS t
WHERE t.avg_sal > 15000;
```
> **两条硬规定**：① 括号外**必须起别名**（如 `AS t`）；② 外层想用哪些列，内层 `SELECT` 就必须吐出哪些列（**不能写 `SELECT 1`**）。

---

### 9.5 窗口函数入门（`ROW_NUMBER` / `LAG` / `LEAD`）

> **核心对比（一秒区分 `GROUP BY` 和窗口函数）**：
> - `GROUP BY dept_id` 会把同部门的多个人**压扁成 1 行**（个人明细丢失）；
> - `函数() OVER (PARTITION BY dept_id ORDER BY ...)` **保留原来的每一行明细**，只是划进同一“虚拟小房间”算完后，在最右边**多加一列**！

#### 具体例子 1：分组取 Top-N 黄金两步法（`ROW_NUMBER()` + `FROM (...) AS t`）
**需求**：找出**每个部门工资最高的前 2 名员工**。
```sql
SELECT t.dept_id, t.name, t.salary, t.rn
FROM (
    -- 第 1 步（内层）：按部门分区、工资降序编号，造出带名次的临时表 t
    SELECT dept_id,
           name,
           salary,
           ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rn
    FROM employees
    WHERE salary IS NOT NULL   -- ⚠️ 必须先在内层去空再排号！
) AS t
-- 第 2 步（外层）：只留每组前 2 名
WHERE t.rn <= 2;
```
- **内层临时表 `t` 长这样**：
  | dept_id | name | salary | rn |
  |---|---|---|---|
  | 1 | 张三 | 20000 | **1** |
  | 1 | 李四 | 18000 | **2** |
  | 1 | 王五 | 12000 | 3（外层被筛掉） |
  | 2 | 赵六 | 16000 | **1** |
  | 2 | 钱七 | 15000 | **2** |
- **三个排名的微调区别（并列第一时）**：两人 `20000`，一人 `18000`：
  - `ROW_NUMBER()`：`1, 2, 3`（强行分先后，严格要 N 条时最常用）
  - `RANK()`：`1, 1, 3`（并列占名次，跳过第 2 名）
  - `DENSE_RANK()`：`1, 1, 2`（并列占名次，后面紧接第 2 名）  
- **核心选型边界：`ORDER BY ... LIMIT N` vs `ROW_NUMBER()`**：
  - **全局只要前 N 名**（如“上海急减速总排名前 10”）：直接用 **`ORDER BY ... LIMIT 10`**（少套一层、最快最清晰）。
  - **每组各自取前 N 名**（如“**每个城市**各取前 2 名”）：`LIMIT` 办不到，必须用 **`ROW_NUMBER() OVER (PARTITION BY 分组列 ...)` + 外层 `WHERE rn <= N`**。

#### 具体例子 2：同组内看上/下一行（`LAG` 与 `LEAD`）
**需求**：看每个学生每次月考与上/下一次成绩对照（对应 Pandas `groupby('student_id')` + `.shift(1)`/`.shift(-1)`）。
```sql
SELECT student_id,
       exam_month,
       score,
       LAG(score, 1)  OVER (PARTITION BY student_id ORDER BY exam_month ASC) AS prev_score,
       LEAD(score, 1) OVER (PARTITION BY student_id ORDER BY exam_month ASC) AS next_score
FROM exam_records;
```
| student_id | exam_month | score | prev_score | next_score |
|---|---|---|---|---|
| S01 | 2026-09 | 80 | **`NULL`**（第 1 次没前人） | 85 |
| S01 | 2026-10 | 85 | 80 | 92 |
| S01 | 2026-11 | 92 | 85 | **`NULL`**（末次没后人） |
| S02 | 2026-09 | 70 | **`NULL`**（`PARTITION BY` 防跨人/跨车串行！） | 75 |
| S02 | 2026-10 | 75 | 70 | **`NULL`** |

#### 具体例子 3：窗口聚合（组内占比 / 累计求和 / 滑动窗口 `ROWS BETWEEN`）
```sql
SELECT brand,
       name,
       selling_price,
       -- 1. 组内均值（不压扁行数，直接贴在每行右边，方便算“比同品牌均价贵多少”）
       AVG(selling_price) OVER (PARTITION BY brand) AS brand_avg_price,
       -- 2. 组内占比（⚠️ SQLite 整数相除会截断，分子乘 1.0 转浮点！）
       ROUND(1.0 * selling_price / SUM(selling_price) OVER (PARTITION BY brand), 4) AS price_share,
       -- 3. 滑动窗口（前 2 行到当前行，共 3 行滚动均值，对应 Pandas .rolling(3).mean()）
       AVG(selling_price) OVER (
           PARTITION BY brand
           ORDER BY year ASC
           ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
       ) AS rolling3_avg
FROM used_cars;
```
- **窗口帧关键词备查**（`ROWS BETWEEN 起点 AND 终点`）：`UNBOUNDED PRECEDING`（从组内第 1 行开始，累计求和用）、`N PRECEDING`（往前 N 行）、`CURRENT ROW`（当前行）、`N FOLLOWING`（往后 N 行）。
- **`1.0 * 分子 / 分母` 浮点除法原理（防占比归零）**：
  - SQLite / PostgreSQL 里**整数 ÷ 整数 = 直接砍掉小数**（如 `3 / 10 = 0`、`5 / 2 = 2`）；乘除法从左往右算，只要**最前面分子乘 `1.0`** 升级成浮点数，右边分母就会自动提升为浮点数参与除法（所以后面分母无需再乘 `1.0`）。
  - ⚠️ **绝不能反写成 `分子 / 分母 * 1.0`**（会先算完 `3 / 10 = 0`，再乘 `1.0` 仍为 `0.0`，救不回来！）；尽管 `AVG()` 返回值本身已是小数，但写除法一律前置 `1.0 *` 是最稳妥的工程习惯（等价于 `CAST(分子 AS REAL) / 分母`）。

---

### 9.6 SQL 作用域与报错排雷速查表（10 条）

写完报错或查出 0 行，按顺序对照下面 10 条一秒定位：

| 报错现象 / 踩坑表现 | 真正原因 | 正确改法 |
|---|---|---|
| 同层刚写了 `AS prev_speed`，下一行写 `prev_speed - ego_speed` 报错 | 同一个 `SELECT` 里所有列**同时计算**，不能互引刚起的别名 | 内层只算 `prev_speed`，把差值放到**外层 `SELECT`** 去算 |
| 在 `WHERE` 里直接用 `SELECT` 里的别名或 `ROW_NUMBER()` 报错 | SQL 先跑 `WHERE` 后跑 `SELECT`，此时别名和名次还没生出来 | 要么在 `WHERE` 写原始公式（如 `t.prev_speed - t.ego_speed > 20`），要么包一层 `FROM (...) AS t` |
| 窗口升序排 Top-N，外层 `IS NOT NULL` 过滤后变成 **0 行** | SQLite 升序时 **`NULL` 排在最前面**，已经把 `rn = 1, 2` 抢走了 | **`IS NOT NULL` 必须放在算 `ROW_NUMBER()` 的内层 `WHERE` 里** |
| 在 `FROM (...) AS t` 括号内写了 `where t.col`，或在括号外写了 `where a.col` | **括号内外作用域隔离**：括号内只认 `a/b`，出括号后只认 `t` | 括号内全用 `a.`/`b.`，括号外全用 `t.` |
| `ORDER BY t.speed_drop DESC` 报找不到列 | `speed_drop` 是在最外层 `SELECT` 算的，内层 `t` 里根本没有它 | `ORDER BY` 直接写外层别名 **`ORDER BY speed_drop DESC`**（不加 `t.`） |
| `WHERE car_id IN (SELECT city FROM car_cfg ...)` 查出 0 行 | `IN` 左右两边不是同一类编号，拿 `'C03'` 去 `'Shenzhen'` 里找 | 保持里外列一致：`car_id IN (SELECT car_id FROM car_cfg ...)` |
| `LEFT JOIN` 连表后主表总行数莫名翻倍 | 右表连接键（如 `car_id`）没洗或有重复行 | 连表前先对右表子查询 `SELECT DISTINCT UPPER(TRIM(car_id)) ...` |
| 混用 `SELECT` 散列与 `GROUP BY` 报错 | `GROUP BY` 把多行压成了 1 行，散列不知道取哪一行 | `SELECT` 里只能留 `GROUP BY` 列和套了聚合函数的列 |
| `NOT IN (SELECT ...)` 查出 **0 行**（明明有未匹配数据） | 子查询结果里混进了哪怕 1 个 `NULL`，三值逻辑全变 `UNKNOWN` | 反向排除一律改用 **`NOT EXISTS (SELECT 1 FROM 副表 WHERE 副表键 = 主表键)`** |
| 算占比 / 接管率相除结果全变 **`0`** 或小数被截断 | SQLite 整数 ÷ 整数直接砍小数（或误写成 `a / b * 1.0` 先除后乘） | 除法最前面加 `1.0 *`：**`1.0 * 分子 / 分母`**（只乘分子即可，顺序绝不可反） |

---

### 9.7 复杂综合 SQL 五步拆解流水线（从内往外搭乐高法）

> **铁律**：写多层综合 SQL **严禁从第 1 行硬写到最后 1 行**，也**不要先搭外层空壳再往里塞**（脑袋同时记 3 层别名必乱）。永远按数据流动顺序 **从内往外一层一层包壳 + 每写完一层就先跑一遍验证**！

1. **定主角 & 洗脏维表**：先确认最终 1 行代表什么（放 `FROM` 当**左表/主表**）；如果配角表是脏表（空格/大小写/重复行），先单独写 3 行去重子查询 `(SELECT DISTINCT UPPER(TRIM(键)) AS 键, 所需列 FROM 脏表) AS b`（可先单独跑确认不重行）。
2. **主连维表拼宽表**：`FROM 主表 AS a LEFT JOIN (干净维表) AS b ON a.键 = b.键`（只拼表，不掺杂无关过滤）。
3. **贴行级过滤 (`WHERE` / `IN` / `NOT EXISTS`)**：把能在开窗/聚合前踢掉的行放进 `WHERE`（反向排除用 `WHERE NOT EXISTS (SELECT 1 FROM 副表 AS m WHERE m.键 = a.键)`；⚠️ 若接下来要算 `LAG` 连续帧，不可在开窗前按单帧属性如 `weather` 切片，只能按整车切）。
4. **判断要不要“套壳 `AS t`”**：
   - 只需普通汇总（`GROUP BY + HAVING`）→ **不套壳**，直接写完 `SELECT / ORDER BY / LIMIT` 交卷；
   - 需要用**窗口函数结果**（`rn <= 3`、`prev_speed - ego_speed > 20`）再做过滤或二次计算 → 在当前层 `SELECT` 算出开窗列（可先单独跑通看列齐不齐），然后拿大括号整体包成 `FROM ( ... ) AS t`。
5. **外层清空内存，只认 `t.` 收口**：出了 `) AS t`，忘掉里面所有 `a / b / m`；外层只干 4 件事：① `SELECT` 最终列 + 算差值/`CASE WHEN`；② `WHERE` 过滤开窗列（补 `t.prev_speed IS NOT NULL`）；③ `ORDER BY`（直接写外层别名，不乱加 `t.`）；④ `LIMIT N`。

> **10 秒防乱口诀**：**先洗脏表 → 主连维表 → 贴 `WHERE`（含 `NOT EXISTS`）→ 开窗算列（先跑通！）→ 整体套壳 `AS t` → 外层只认 `t` 收口。**

---

### 9.8 CTE 公用表表达式（`WITH`）与标准执行顺序定案（Day 21 进阶）

#### 1. 标准 SQL 逻辑执行顺序（面试唯一权威版）
```text
FROM / JOIN  →  WHERE  →  GROUP BY  →  HAVING  →  SELECT（含窗口函数 OVER() 与 AS 别名）  →  DISTINCT  →  ORDER BY  →  LIMIT / OFFSET
```
- **铁律**：窗口函数 `OVER()` 发生在 `HAVING` 之后、`ORDER BY` / `LIMIT` 之前（与 `SELECT` 同阶段）。所以 `WHERE`/`HAVING` 绝不能用窗口别名，`ORDER BY` 可以直接用 `SELECT` 别名和窗口别名，`LIMIT` 永远在最后截断。

#### 2. `WITH 临时表名 AS (...)`（CTE：终结套娃括号的神器）
- **本质**：把派生表子查询 `FROM (...) AS t` 拆出来放到最顶部起个名字，像写 Python 变量 `step1 = ...` → `step2 = ...` 一样**从上往下写流水账**。
```sql
-- 写法对比：把多层套娃拆成 2 张命名临时表，从上往下直读
WITH clean_cfg AS (
    -- 第 1 步：先洗干净脏维表
    SELECT DISTINCT UPPER(TRIM(car_id)) AS car_id, hw_version, city
    FROM raw_car_cfg
),
speed_window AS (
    -- 第 2 步：直接引用上面的 clean_cfg 拼表并开窗
    SELECT f.car_id, c.hw_version, f.frame_id, f.ego_speed,
           LAG(f.ego_speed, 1) OVER (PARTITION BY f.car_id ORDER BY f.frame_id ASC) AS prev_speed
    FROM road_frames AS f
    LEFT JOIN clean_cfg AS c ON f.car_id = c.car_id
)
-- 第 3 步：主查询直接 FROM speed_window 收口（零嵌套！）
SELECT car_id, hw_version, frame_id,
       ROUND(prev_speed - ego_speed, 2) AS speed_drop
FROM speed_window
WHERE prev_speed IS NOT NULL
  AND prev_speed - ego_speed > 20
ORDER BY speed_drop DESC
LIMIT 10;
```
- **3 条语法铁律（最易手滑）**：
  1. 整段 SQL 顶部**只写 1 个 `WITH`**，多个临时表之间用**英文逗号 `,`** 分隔（绝不能写第二个 `WITH`）；
  2. **最后一个**临时表的 `)` 后面**不能加逗号**，直接紧跟主查询 `SELECT`；
  3. CTE 临时表只在当前这一条 SQL（到分号 `;` 为止）里存活，跑完自动销毁，且可在下面被**反复引用多次**。

#### 3. Python `sqlite3` 持久化建库与查库（告别 `:memory:` 内存库）
- **核心区别**：`sqlite3.connect(":memory:")` 程序一关数据就没了；换成真实文件路径 `sqlite3.connect("out/cars.db")` 就会在硬盘生成永久 `.db` 数据库文件，以后随时直接连上去写 SQL。
```python
import sqlite3
import pandas as pd

df = pd.read_csv("out/car_clean.csv")
conn = sqlite3.connect("out/cars.db")                                # 1. 连接/新建本地 .db 文件
df.to_sql("used_cars", conn, if_exists="replace", index=False)       # 2. 写入表（重跑时覆盖，不写索引列）
cnt = pd.read_sql_query("SELECT COUNT(*) AS n FROM used_cars", conn) # 3. 查回来做硬校验
assert cnt["n"].iloc[0] == len(df), "入库行数与 CSV 不一致！"
conn.close()                                                         # 4. 关闭连接释放文件锁
```

#### 4. 大厂高频组合技：条件计数 + “先聚合再开窗算全局/累计占比”（Day 22 补充）
- **条件计数（一行同时算总数 + 子类数 + 子类占比）**：用 `SUM(CASE WHEN 条件 THEN 1 ELSE 0 END)` 把满足条件的行变 `1`、不满足变 `0` 再求和，不用拆多张表 `JOIN`：
```sql
SELECT brand,
       COUNT(*) AS car_cnt,
       SUM(CASE WHEN transmission_type = 'Automatic' THEN 1 ELSE 0 END) AS auto_cnt,
       ROUND(1.0 * SUM(CASE WHEN transmission_type = 'Automatic' THEN 1 ELSE 0 END) / COUNT(*), 4) AS auto_rate,
       -- ⚠️ 条件均值严禁写 ELSE 0！缺省 ELSE 返回 NULL，AVG() 会自动跳过不计入分母；若写 0 会把分母撑大拉低均值
       ROUND(AVG(CASE WHEN transmission_type = 'Automatic' THEN selling_price END), 0) AS auto_avg_price
FROM used_cars
GROUP BY brand;
```
- **空括号全局窗口 `OVER ()` 与累计占比**：`OVER ()` 括号里留空 = 把当前整张结果表当成 1 个大房间汇总；配合 `WITH` 先 `GROUP BY` 压成汇总表，再在主查询里算**市场份额**与**帕累托累计份额**：
```sql
WITH stat AS (
    SELECT brand, COUNT(*) AS car_cnt
    FROM used_cars
    GROUP BY brand
)
SELECT brand,
       car_cnt,
       -- 全局份额：分母是全表所有品牌之和
       ROUND(1.0 * car_cnt / SUM(car_cnt) OVER (), 4) AS market_share,
       -- 累计份额：按车数从高到低，从第 1 行一路累加到当前行
       ROUND(
           1.0 * SUM(car_cnt) OVER (ORDER BY car_cnt DESC ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)
           / SUM(car_cnt) OVER (),
           4
       ) AS cum_share
FROM stat
ORDER BY car_cnt DESC;
```
> **注意**：`SUM(col) OVER (ORDER BY col DESC)` 在遇到两行 `col` 值相同时，默认按逻辑范围 `RANGE` 会把并列行一起打包累加；加上 **`ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`** 就能严格按物理逐行累加，工程与面试里更稳妥。



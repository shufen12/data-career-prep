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

## 8. Matplotlib 基础画图全解（Day 13｜053–056 集）

> **一句话心智模型**：`import matplotlib.pyplot as plt` 里的 **`plt` 是整个画图工具箱**（不是“折线图”）。每次画图的动作永远是固定 4 步：**① 铺画纸 (`figure`) → ② 画图形 (`plot/bar/barh/pie`) → ③ 贴标签与辅助线 (`title/xlabel/grid/legend`) → ④ 先保存再关闭 (`savefig` → `close`)**。

---

### 8.1 全局起手式与画布生命周期（必背骨架）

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
plt.close()                             # 关掉当前画纸释放内存（在脚本里批跑多张图时，用 close 代替 show）
```

- **常见装饰函数速查（放在第 2 步之后、第 4 步之前）**：
  - `plt.title('大标题', fontsize=14)`：图表最上方的标题（可加 `fontsize` 调字号）。
  - `plt.xlabel('X 轴名')` / `plt.ylabel('Y 轴名')`：横纵轴名称，**数值列建议顺手写上单位**（如 `'接管率 (%)'`、`'车速 (km/h)'`）。
  - `plt.xticks(刻度列表, rotation=30)`：手动指定横轴显示哪些刻度；字太挤时加 `rotation=30` 倾斜 30 度（比如整点小时直接传 `plt.xticks(summary['hour'])`，避免自动冒出 `7.5` 点）。
  - `plt.xlim(最小值, 最大值)` / `plt.ylim(最小值, 最大值)`：强行拉宽坐标轴范围（常用于给柱尾文字留出空白）。
  - `plt.grid(True, axis='y', linestyle='--', alpha=0.5)`：加虚线网格（`axis='y'` 只画横线，`'x'` 只画竖线，`True` 全画；`alpha=0.5` 是半透明不抢戏）。
  - `plt.legend(loc='best')`：显示图例小框；**前提是画图函数里传了 `label='名字'`**，`loc='best'` 自动找不挡线的位置。

---

### 8.2 四种核心图表详解（场景 + 参数 + 完整模板）

#### 1）折线图 `plt.plot(x, y)` —— 看**随时间 / 顺序**的变化趋势
- **什么时候用**：X 轴是有先后顺序的（月份、日期、小时、第几帧），想看指标是涨了、跌了还是哪段飙升。
- **高频参数**：
  - `marker='o'`：在每个真实数据点上画圆点（也可用 `'s'` 方块、`'^'` 三角），不然只有一根光溜溜的线看不出点在哪。
  - `linestyle='-'`：线型（`'-'` 实线、`'--'` 虚线、`':'` 点线）。
  - `linewidth=2`：线粗细（默认 1.5，写 2 更醒目）。
  - `color='steelblue'` 或 `'r'`：颜色（常用 `'r'` 红、`'b'` 蓝、`'g'` 绿、`'steelblue'` 钢蓝、`'coral'` 珊瑚橙）。
  - `label='2026-10'`：给这条线起名字，配合 `plt.legend()` 才能在图上区分多条线。
- **双线对比模板**（同一张画布连写两次 `plt.plot` 即可）：
  ```python
  plt.figure(figsize=(10, 6))
  plt.plot(s_oct['hour'], s_oct['接管率'], marker='o', linewidth=2, color='tab:blue', label='10月')
  plt.plot(s_nov['hour'], s_nov['接管率'], marker='s', linestyle='--', linewidth=2, color='tab:orange', label='11月')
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

#### 2）竖向柱状图 `plt.bar(x, height)` —— **少数几个分类**比大小
- **什么时候用**：分类在 **2～6 个左右**、名字较短（如不同天气：`晴天/雨天/雾天`、不同车型级别），竖着比柱子高矮。
- **高频参数**：
  - `width=0.5`：柱子胖瘦（范围 `0~1`，默认 `0.8` 偏胖，`0.5` 比较清爽）。
  - `color='steelblue'`：柱子颜色（想按柱子分别上色可传列表 `['gray', 'red', 'blue']`）。
  - `edgecolor='black'`：给柱子加黑边框，打印或浅色时更清晰。
- **柱顶标数字固定两行**：
  ```python
  plt.figure(figsize=(8, 5))
  bars = plt.bar(summary['weather'], summary['接管率'], width=0.5, color='steelblue')
  plt.bar_label(bars, fmt='%.1f%%', padding=3)       # padding=3 让数字离柱顶空出 3 像素
  plt.ylim(0, summary['接管率'].max() * 1.15)        # 顶部多留 15% 空白，防止数字顶到天花板
  plt.title('不同天气接管率 (%)')
  plt.xlabel('天气')
  plt.ylabel('接管率 (%)')
  plt.grid(axis='y', linestyle='--', alpha=0.5)
  plt.tight_layout()
  plt.savefig('out/weather_bar.png', dpi=150)
  plt.close()
  ```

#### 3）横向条形图 `plt.barh(y, width)` —— **分类多 / 名字长 / 做排名**首选
- **什么时候用**：超过 5 个分类，或者分类名字长（汽车品牌、路段名、Top 10 报错原因），竖着画 X 轴文字会挤成一团，**横过来画文字永远好读**。
- **三大关键差异（必记）**：
  1. **粗细参数叫 `height=0.5`**（竖柱用 `width=`，横条用 `height=`，写错直接报 `TypeError`）。
  2. **排序逻辑**：`barh` 是**从下往上**按顺序画第 0、1、2 行；所以想让**最高/最差的排在最顶上**，排序时必须用 **`ascending=True`（升序）**！
  3. **轴标题别写反**：横过来之后，分类在 Y 轴（`ylabel`），数字在 X 轴（`xlabel`），辅助线用 `plt.grid(axis='x', ...)`。
- **完整模板**：
  ```python
  summary = summary.sort_values('接管率', ascending=True).reset_index(drop=True)

  plt.figure(figsize=(10, 6))
  bars = plt.barh(summary['brand'], summary['接管率'], height=0.5, color='coral')
  plt.bar_label(bars, fmt='%.1f%%', padding=3)        # 数字贴在每根横条最右端
  plt.xlim(0, summary['接管率'].max() * 1.15)         # 右侧多留 15% 空白，防止数字贴边框被裁
  plt.title('各品牌接管率排名 (%)')
  plt.xlabel('接管率 (%)')
  plt.ylabel('汽车品牌')
  plt.grid(axis='x', linestyle='--', alpha=0.5)
  plt.tight_layout()
  plt.savefig('out/brand_barh.png', dpi=150)
  plt.close()
  ```
  *(注：`fmt` 常用格式：`'%.0f'` 整数、`'%.1f'` 1 位小数、`'%.2f'` 2 位小数、`'%.1f%%'` 带百分号的小数。)*

#### 4）饼图 `plt.pie(sizes, labels=...)` —— 看各部分占总体的**百分比构成**
- **什么时候用**：只看“谁占大头、各自占百分之几”，且分类**不超过 5～6 个**（分类一多扇区细得像头发丝，立刻改用条形图）。
- **两大铁律**：
  1. **第一个参数必须是统计出来的数字**（比如先 `groupby` 算 `样本数` 或 `value_counts()`），**绝不能直接塞进一列原始字符串**（会报 `TypeError: '<' not supported between instances of 'str' and 'int'`）。
  2. **`labels=` 千万别手写死，用 `.tolist()` 动态对齐**：直接从同一张 `summary` 表里取分类列并转成列表（`labels=summary['hw_version'].tolist()`），既防数据顺序变了贴错标签，又能消除 VS Code 的 `Series` 类型红线。
- **高频参数与完整模板**：
  ```python
  summary = df_clean.groupby('hw_version', as_index=False).agg(样本数=('trip_id', 'count'))

  plt.figure(figsize=(7, 7))
  plt.pie(
      summary['样本数'],
      labels=summary['hw_version'].tolist(),  # 动态取标签 + .tolist() 防红线
      autopct='%.1f%%',                       # 扇区里自动标 1 位小数百分比
      startangle=90,                          # 从正上方 12 点钟位置开始画，观感更正
      shadow=False                            # True 可加立体阴影（正式报告通常 False 更清爽）
  )
  plt.title('各硬件版本样本占比')
  plt.axis('equal')                           # 强制等比例，防止圆被压扁成椭圆
  plt.tight_layout()
  plt.savefig('out/hw_pie.png', dpi=150)
  plt.close()
  ```
  *(扩展小技巧：如果想把某一个重点扇区往外“拽”出来突出显示，可加 `explode=[0, 0.08, 0, 0]`，数值对应第几块往外拉多远。)*

---

### 8.3 实战避坑检查表（出图不对先对照这 5 条）
1. **导出是全白图** → 检查 `plt.savefig(...)` 有没有写在 `plt.show()` 后面（`show()` 会清空画布）。
2. **两张图的线叠在一张图上** → 每画下一张图前忘记写 `plt.figure(...)` 或上一张忘写 `plt.close()`。
3. **文字被图片边缘裁掉一半** → 保存前漏了 `plt.tight_layout()`，或者柱尾/柱顶标数字后忘用 `xlim`/`ylim` 留出 15% 余量。
4. **单系列图还硬加图例** → 只有 1 根柱子或 1 组横条且标题/轴标签已写清指标时，**不需要**加 `label=` 和 `plt.legend()`，省掉图例框版面更干净。
5. **传给 `plt.plot` / `plt.bar` 报 KeyError** → `groupby` 时忘了写 `as_index=False`，导致分组列跑去当索引了。

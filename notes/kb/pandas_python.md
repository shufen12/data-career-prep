# Pandas & Python / 可视化实战速查

> **返回总导航**：[_index.md](./_index.md) ｜ **老版全量字典备份**：[archive/cheatsheet_v1_legacy.md](../archive/cheatsheet_v1_legacy.md)
> **边界提示**：基础语法/拼写已结业交还 VS Code `Pylance`/`Ruff`，本表专注**数据分析 6 步 SOP、Pandas 高频实战、脱水精炼 Matplotlib 与工程兜底**。

## 三分钟考前速览

> **本表秒跳**：[文件读写](#文件读写与read-csv表头坑) ｜ [验尸四件套](#终端防折叠与数据验尸四件套) ｜ [sqlite3建库](#python-sqlite3持久化建库) ｜ [切片筛选](#二维切片与布尔筛选) ｜ [5步清洗与assert](#数据清洗五步铁序与assert质检) ｜ [分箱与时间](#分箱cut与时间dt处理) ｜ [聚合回贴与滑窗](#分组聚合回贴与多车滑窗) ｜ [变形与merge](#宽长表变形与多表合并-concat-merge) ｜ [Matplotlib选图](#按分析目的选图总览) ｜ [Python与Linux](#python工程与linux-git备查)

- **数据分析 6 步 SOP 口诀**：`1. 定问题与字段底线 → 2. 先验尸（只看不改）→ 3. 按序 5 步洗 → 4. 装 assert 安检门 → 5. 算指标拆维度 → 6. 写 3 句人话结论`（第 6 步见 [业务结论生产级闭环流](./business_metrics.md#业务结论生产级闭环流)）
- **Pandas 3.x 三条铁律**：
  1. 统一用 `df = df.方法(...)` 接返回值，**不用 `inplace=True`**；
  2. 前后向填充直接写 `.ffill()` / `.bfill()`（弃用 `fillna(method='ffill')`）；星期几写 `.dt.day_of_week`；
  3. 清洗铁序：**统一格式 → 按时间升序去重保最新 → 安全转数字 → 剔物理异常（放行合法 `NaN`）→ 先删必删空行 → 再填可救均值 → `reset_index(drop=True)`**。
- **Top 4 高频防雷**：`pd.read_csv` 表头错位｜`to_csv` 漏 `utf-8-sig` & `index=False`｜多车滑窗漏 `groupby('car_id')` 跨车串行｜`merge` 右表重复键致主表行数暴涨。

---

## 数据读写与sqlite3持久化

### 文件读写与read-csv表头坑
| 场景 / 格式 | 正确写法 | 避坑边界 |
|---|---|---|
| 原文件**无表头**自命名 | `pd.read_csv(path, header=None, names=['a', 'b'])` | ❌ 写 `header=0` 会静默吞掉第 1 行真数据 |
| 原文件**有旧表头**要替换 | `pd.read_csv(path, header=0, names=['a', 'b'])` | ❌ 漏 `header=0` 会把老表头当第 0 行数据 |
| Tab 分隔 / Excel / JSON 读 | `sep='\t'` / `pd.read_excel(p, sheet_name=0)` / `pd.read_json(p)` | Excel 需装 `openpyxl` |
| **CSV 写出** | `df.to_csv('out/a.csv', index=False, encoding='utf-8-sig')` | 必加 `index=False` + `utf-8-sig` 防 Windows Excel 乱码 |
| **JSON 写出** | `df.to_json('out/a.json', orient='records', force_ascii=False)` | 保留中文不转义 |

### 终端防折叠与数据验尸四件套
```python
pd.set_option('display.max_columns', None)                 # 展开全部列，不打 ...
pd.set_option('display.width', 1000)                       # 防横向折行
pd.set_option('display.float_format', '{:,.2f}'.format)    # 千分位小数，防百万大数漏看 0

# 验尸 4 件套（只看不改）
df.shape; df.head(); df.dtypes                             # 抓混入脏字符变成 object/str 的数值列
len(df), df['主键列'].nunique()                             # 查主键重复
df.isna().sum(); df.describe()                             # 查缺失 + 极差(max-min)与 std/mean（勿单凭 mean≈50% 判平稳）
```
- 🔗 **跨表直跳**：Power BI 接入端同类验型见 [Power-Query接入与验型](./bi_excel.md#power-query接入与验型)。

### Python-sqlite3持久化建库
```python
import sqlite3, pandas as pd

df = pd.read_csv("out/car_clean.csv")
conn = sqlite3.connect("out/cars.db")                                # 硬盘持久化，告别 :memory:
df.to_sql("used_cars", conn, if_exists="replace", index=False)       # 覆盖写表，不写索引列
cnt = pd.read_sql_query("SELECT COUNT(*) AS n FROM used_cars", conn)
assert cnt["n"].iloc[0] == len(df), "入库行数与 CSV 不一致！"
conn.close()                                                         # 释放文件锁
```
- 🔗 **跨表直跳**：建库后 CTE 查库见 [CTE语法铁律-WITH](./sql.md#cte语法铁律-with)｜Data+AI 确定性 SQL 底座见 [确定性计算与LLM解耦](./ad_nuscenes.md#确定性计算与llm解耦)。

---

## 切片筛选与五步清洗铁序

### 二维切片与布尔筛选
- **单列 vs 多列**：`df['col']`（`Series`）vs `df[['c1', 'c2']]`（`DataFrame`）。
- **`[管行, 管列]`**：`df.loc[1:3, ['brand', 'city']]`（标签、**双闭含 3**）vs `df.iloc[1:4, [0, 4]]`（整数位置、**左闭右开不含 4**）；单格用 `.at` / `.iat`。
- **多条件与判空**：用 `&` / `|` / `~` 且**每个条件单独加括号**；多值用 `.isin([...])`；判空用 `.notna()` / `.isna()`（❌ 严禁 `!= None`）。
- **布尔 `Series` 联动**：`df.loc[hit, 'frame_id']`；判断是否有命中写 `if hit.any():`（❌ 绝不写 `if hit:`）；全命中用 `hit.all()`。
- **排序与 Top-N**：`df.sort_values(['price', 'km'], ascending=[False, True])`；`df.nlargest(3, 'price')[['brand', 'price']]`（`Series.nlargest(3)` 不传列名）；链式保留小数必加括号 `(df['a'] / df['b']).round(2)`。

### 数据清洗五步铁序与assert质检

#### 去重保最新与安全转类型
```python
# 1. 统一文本格式 + 按时间升序去重保最新（绝不漏 subset）
df['car_id'] = df['car_id'].str.strip().str.upper()
df = df.sort_values('timestamp').drop_duplicates(subset=['frame_id'], keep='last')

# 2. 安全转类型（脏字符串自动变 NaN 不崩溃；比 .astype(int) 安全）
df['speed_kmh'] = pd.to_numeric(df['speed_kmh'], errors='coerce')
df['ts'] = pd.to_datetime(df['ts'])
```
- 🔗 **跨表直跳**：SQL 同构去重保最新见 [分组TopN](./sql.md#分组topn) 与 [脏维表先去重防行数暴涨](./sql.md#脏维表先去重防行数暴涨)。

#### 合法空值通行证与先删后填
```python
# 3. 挡物理异常且放行合法/待填 NaN（❌ 直接 (col >= 0) 会顺手把 NaN 行一起杀掉！）
df = df[df['speed_kmh'].isna() | ((df['speed_kmh'] >= 0) & (df['speed_kmh'] <= 200))]

# 4. 先删核心必删空行（必须在算均值填充前做，防脏行污染均值）
df = df.dropna(subset=['min_ttc'])

# 5. 再填可救空值 + 重置索引（全程打印各步行数变化，如 240 -> 225 -> 208）
df['weather'] = df['weather'].ffill()
df['speed_kmh'] = df['speed_kmh'].fillna(df['speed_kmh'].mean())
df_clean = df.reset_index(drop=True)
```
- 🔗 **跨表直跳**：智驾 `min_ttc` 合法空值口径见 [min-ttc合法空值避坑](./ad_nuscenes.md#min-ttc合法空值避坑)｜SQL 空值三值逻辑见 [NOT-IN遇NULL全灭与NOT-EXISTS](./sql.md#not-in遇null全灭与not-exists)。

#### assert出厂安检门
```python
# 6. 出厂质检门（卡在 df_clean 与 to_csv 之间；多列必须 .all().all()，禁写 .sum().all()）
assert df_clean['frame_id'].is_unique, "主键仍有重复！"
assert df_clean['speed_kmh'].notna().all(), "禁空列仍有空值！"
assert (df_clean[['min_ttc', 'speed_kmh']] >= 0).all().all(), "存在负值脏数据！"
```
- **边界说明**：主键/金额等禁空列硬拦 `notna().all()`；合法空值列（如无前车时的 `min_ttc`）带 `isna() | (...)` 通行证；后续分析统一只用 `df_clean`。
- 🔗 **跨表直跳**：Power BI 接入验型见 [Power-Query接入与验型](./bi_excel.md#power-query接入与验型)｜异动数据熔断见 [异动排查三步法先数后业](./business_metrics.md#异动排查三步法先数后业)｜LLM 前置强校验见 [确定性计算与LLM解耦](./ad_nuscenes.md#确定性计算与llm解耦)。

#### 静默算错数三大高频坑
| 静默暗坑 | ❌ 错误写法（不报错但算错） | ✅ 正确写法 | 底层原因 |
|---|---|---|---|
| **排序 `NaN` 沉底坑 `iloc[-1]`** | `df.sort_values('a', ascending=False).iloc[-1]` | `df.dropna(subset=['a']).sort_values('a', ascending=False).iloc[-1]` 或 `df.loc[df['a'].idxmin()]` | `sort_values` 默认 `na_position='last'`，末尾全是 `NaN` 行，取到的是空值行而非真正最小值 |
| **裸 `dropna()` 误杀合法空值** | `df.dropna().sort_values('v')` | `df.dropna(subset=['v']).sort_values('v')` | 裸 `dropna()` 任意 1 列为 `NaN` 就整行删除，把无行人/无两轮车等合法空值行连带极值帧全部误杀 |
| **`.notna().count()` 恒得总行数** | `df['v'].notna().count()` | `df['v'].notna().sum()` 或 `df['v'].count()` | `.notna()` 已把空值转为 `False`（零空值），再 `.count()` 会把 `True`/`False` 全部算作非空 |
| **`if`/`assert` 吃整列布尔** | `if df['a'] <= -3:` / `assert df['a'] == df['b']` | 直接赋值 `df['flag'] = df['a'] <= -3`；校验加 `.all()` | `if` 和 `assert` 只接单个标量 `bool`，整列 `Series[bool]` 必须聚合为单值；另幂运算 `**` 高于 `/`，开根号必写 `** 0.5` 或 `** (1/2)` |
| **安检门多写 `.any()` 致断电** | `assert (df['x'].isna().any() \| (df['x'] > 0)).all()` | `assert (df['x'].isna() \| (df['x'] > 0)).all()` | `.isna().any()` 塌缩成单个 `True`，与整列做 `\|` 广播后全部行恒为 `True`，负值脏数据也能静默通关 |
| **分组比率“均值套比率”** | `df.groupby('s')['occ_rate'].mean()` | `g['heavy_occ'].sum() / g['ann_cnt'].sum()` | 逐帧求均值会把 1 框帧（100%）与 99 框帧（0%）权重硬拉平算错数十倍；汇总比率一律总量除总量 |
| **手写复制导图串 token / `iterrows` 标红** | 手动复制 `top1/top2/top3` 或 `i + 1` 被 Pylance 报 `Hashable` | `for rank, tok in enumerate(df['tok'], start=1):` | 复制粘贴极易漏改变量名静默出重复图；`enumerate(..., start=1)` 永为纯 `int` 零标红且不怕忘 `reset_index` |
| **含合法 `NaN` 列直接 `assert` 比较** | `assert (df['a'] >= df['b']).all()` | `assert (df['a'].isna() \| (df['a'] >= df['b'])).all()` | `NaN >= 任何数` 恒为 `False`，直接触发假报错；必显式用 `.isna() \| (...)` 放行合法空值 |
| **筛选后误用原表 `df` / 单元格塞列表 / `Agg` 倒置** | `df.sort_values(...)` 忘改子表名；单元格存 `[d, x]`；`use("Agg")` 放 `pyplot` 后 | 全程核对子表变量名；1 格仅存 1 标量；`matplotlib.use("Agg")` 置 `import pyplot` 前 | 复用原表名静默导错整批结果；列表落 CSV 变字符串毁后续数值计算；`Agg` 放后端初始化后失效 |

- 🔗 **跨表直跳**：nuScenes 运动学与自车系投影实踩案例见 [自车运动学特征与急刹三证核验](./ad_nuscenes.md#自车运动学特征与急刹三证核验) 与 [自车坐标系投影与三轮降噪漏斗](./ad_nuscenes.md#自车坐标系投影与三轮降噪漏斗)｜筛选布尔面具见 [二维切片与布尔筛选](./pandas_python.md#二维切片与布尔筛选)。

---

## 分箱时间分组滑窗与合并

### 分箱cut与时间dt处理
- **指定边界分箱**：`pd.cut(df['speed'], bins=[0, 40, 80, float('inf')], labels=['低', '中', '高'], include_lowest=True)`。
  - **避坑**：默认左开右闭 `(a, b]`，`0` 会落成 `NaN`，故必加 `include_lowest=True`（或改 `right=False` 左闭右开）；`bins` 有 $n+1$ 个端点对应 $n$ 个 `labels`。
- **等频分箱**：`pd.qcut(df['speed'], q=4, labels=['Q1', 'Q2', 'Q3', 'Q4'])`。
- **时间部件与重采样**：`pd.to_datetime` 后用 `.dt.year/.month/.day/.hour/.day_of_week/.date`；按时段汇总 `df.set_index('ts').resample('1h')['speed'].mean()`。
- 🔗 **跨表直跳**：DAX 多分支离散打标见 [SWITCH多分支新建列](./bi_excel.md#switch多分支新建列)｜SQL 条件打标见 [条件计数与条件均值-CASE-WHEN](./sql.md#条件计数与条件均值-case-when)。

### 分组聚合回贴与多车滑窗

#### 多指标命名聚合-groupby-agg
```python
# 必加 as_index=False 防分组列变索引；含分箱列加 observed=False 防警告
summary = df.groupby(['weather', 'speed_level'], as_index=False, observed=False).agg(
    样本数=('event_id', 'count'),      # count 仅非空；size 含空；nunique 去重计数
    接管次数=('is_takeover', 'sum'),
    平均TTC=('min_ttc', 'mean')
)
```
- 🔗 **跨表直跳**：SQL 聚合与条件统计见 [条件计数与条件均值-CASE-WHEN](./sql.md#条件计数与条件均值-case-when)｜DAX 基础聚合见 [面试必背六大基础DAX积木](./bi_excel.md#面试必背六大基础dax积木)。

#### 分组均值回贴原表-transform
```python
# 不压扁行数，直接把每组均值回贴到每一行（同构于 SQL AVG() OVER / DAX ALLEXCEPT）
df['brand_avg'] = df.groupby('brand')['selling_price'].transform('mean')
```
- 🔗 **跨表直跳**：SQL 窗口回贴见 [窗口函数与高频母题](./sql.md#窗口函数与高频母题)｜DAX 同构写法见 [动态品牌分层-CALCULATE-ALLEXCEPT](./bi_excel.md#动态品牌分层-calculate-allexcept)｜业务防截断偏差见 [禁拿因变量切分组防截断偏差](./business_metrics.md#禁拿因变量切分组防截断偏差)。

#### 多车分车滑窗-rolling
```python
# 必须先按 [车, 时间] 升序并在全量 df_clean 上跑；剥掉第 0 层分组索引贴回原表
df = df.sort_values(['car_id', 'timestamp']).reset_index(drop=True)
df['roll3_speed'] = (
    df.groupby('car_id')['ego_speed']
      .rolling(3).mean()
      .reset_index(level=0, drop=True)
)
```
- 🔗 **跨表直跳**：SQL 相邻行差见 [相邻单步差与环比-LAG](./sql.md#相邻单步差与环比-lag)｜智驾急减速场景见 [核心指标口径与警戒线](./ad_nuscenes.md#核心指标口径与警戒线)。

### 宽长表变形与多表合并-concat-merge
| 操作 | 写法 | 一句话边界 |
|---|---|---|
| 透视汇总（允许重复） | `df.pivot_table(index='w', columns='s', values='v', aggfunc='mean')` | `pivot` 遇重复坐标报错，实战首选 `pivot_table` |
| 宽表变长表 / 炸列表 | `df.melt(id_vars=['id'], var_name='k', value_name='v')` / `df.explode('tags')` | 多指标列拧两列 / 列表格炸多行 |
| 上下硬叠 | `pd.concat([df1, df2], ignore_index=True)` | 必加 `ignore_index=True` 防重复行号 |
| 横向对表 | `merged = pd.merge(main, dim, on='car_id', how='left')` | 异名用 `left_on/right_on`；合并前查右表唯一并 `assert len(merged) == len(main)` 防暴涨 |
- 🔗 **跨表直跳**：SQL 脏维表去重再 `LEFT JOIN` 见 [脏维表先去重防行数暴涨](./sql.md#脏维表先去重防行数暴涨)｜智驾 5 表关联见 [nuScenes五表与Corner-Case挖掘](./ad_nuscenes.md#nuscenes五表与corner-case挖掘)。

---

## Matplotlib脱水实战速查

> **心智模型**：`plt` 是工具箱；固定 4 步 = **① 铺画纸 → ② 画图 → ③ 贴标签 → ④ 先 `tight_layout` + `savefig` 再 `close`**。具体配色/字号参数交由 IDE 与 AI，本节只留高 ROI 骨架。

### 按分析目的选图总览
| 分析目的 | 首选图 & 函数 | 关键输入与特异避坑 |
|---|---|---|
| 看趋势（时间/有序） | 折线图 `plt.plot(x, y)` | 标数字用 `zip` + `plt.text`（不用 `bar_label`） |
| 少数分类比大小（2–6 项） | 竖柱图 `plt.bar(x, h)` | `bar_label` 标柱顶，配合 `ylim` 留 15% 空白 |
| 多分类/长名排高低 | 横条图 `plt.barh(y, w, height=...)` | 宽度改 `height=`，数据源须 `ascending=True` 才能让最大排最上 |
| 看占比（≤6 项） | 饼图 `plt.pie(sizes, labels=...)` | 先聚合传数字，标签转 `.tolist()` |
| 看单列分布 | 直方图 `plt.hist(x, bins=...)` | 传原始连续数值列，柱紧挨 |
| 抓中位数与离群极值 | 箱线图 `plt.boxplot(data, tick_labels=...)` | **本机 Matplotlib 3.11+ 必用 `tick_labels=`**（旧 `labels=` 报错） |
| 两列连续值相关性 | 散点图 `plt.scatter(x, y, s=..., alpha=...)` | 抓相关性与离群角落点 |
| 多图拼看板 | `fig, axes = plt.subplots(行, 列, figsize=...)` | 子图设标题/轴名全加 **`set_`**（`ax.set_title`），总标题 `fig.suptitle` |

### 中文防乱码与画布四步骨架
```python
import os, matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']  # 中文防方块
plt.rcParams['axes.unicode_minus'] = False                       # 负号防方块
os.makedirs('out', exist_ok=True)

fig, ax = plt.subplots(figsize=(10, 6))
# ... ax.plot / ax.bar / ax.set_title / ax.set_xlabel / ax.grid(axis='y', ls='--', alpha=0.5) ...
plt.tight_layout()
plt.savefig('out/chart.png', dpi=150)   # 必须在 show() 之前！
plt.close()                             # 批跑脚本必关画布防叠图/漏内存
```

### Matplotlib七条避坑检查表
1. **导出白图** → `savefig()` 误写在 `show()` 后（`show()` 清空画布）。
2. **两图叠在一起** → 未建新 `figure`/`subplots` 或上张忘 `plt.close()`。
3. **中文/数字被裁切** → 漏 `plt.tight_layout()` 或标数字后未用 `xlim`/`ylim` 留 15% 余量。
4. **单系列硬加图例** → 仅 1 组柱子且标题已写清指标时，勿加 `label=` 与 `legend()`。
5. **画图 `KeyError`** → `groupby` 忘加 `as_index=False`，分组列跑进索引。
6. **箱线图报 `labels` 参数错** → Matplotlib 3.11+ 一律改 `tick_labels=`。
7. **子图 `axes[0].title()` 报错** → 子图对象须用 `set_title`/`set_xlabel`/`set_ylabel`。

---

## Python工程与Linux-Git备查

- **文件安全读写**：`with open('data/a.txt', 'r', encoding='utf-8') as f:`（`'r'`/`'w'`/`'a'`）；字符串不可变，`line.strip().split(',')` 必接返回值且带 `()`；异常兜底 `try ... except ValueError ... else ... finally`；工具模块底加 `if __name__ == "__main__":`；禁拿 `list`/`sum`/`str`/`strip` 当变量名。
- **相对路径铁律**：Python 按**终端当前工作目录**找文件（不确定跑 `import os; print(os.getcwd())`）；项目根目录运行写 `data/a.csv`，`src/` 下的 `.ipynb` 写 `../data/a.csv`。
- **Linux / Git 高频命令**：`pwd`、`ls -la`、`mkdir`、`cd ..`、`cat`/`head -n 5`/`tail`/`grep "词" 文件`、`cp`/`mv`/`rm -r`；改远端绑定 `git remote -v` / `git remote set-url origin 新地址`；`.gitignore` 忽略 `__pycache__/`、`*.pyc`、`out/`、`.obsidian/`。

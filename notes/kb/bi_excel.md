# Power BI / DAX & Excel 实战速查

> **返回总导航**：[_index.md](./_index.md)
> **质控边界**：本表只沉淀 **DAX 上下文心智模型、数据建模防坑、公式骨架与业务映射**，严禁记录“点击哪个按钮调字体/换配色”等鼠标 UI 操作流水账。

## 三分钟考前速览

> **本表秒跳**：[Power-Query验型](#power-query接入与验型) ｜ [新建列vs度量值](#新建列与新建度量值) ｜ [比率禁建列案例](#比率禁建列真翻车案例) ｜ [6大基础DAX积木](#面试必背六大基础dax积木) ｜ [DIVIDE与ALL](#divide防除零与all全盘分母) ｜ [动态品牌分层ALLEXCEPT](#动态品牌分层-calculate-allexcept) ｜ [看板交叉筛选](#看板交互与口径对齐)

- **新建列 vs 新建度量值 1 秒拍板**：
  - 要拖进 **X 轴 / 图例 / 切片器 / 筛选器** 做分组维度 → **新建列（Calculated Column）**；
  - 一切 **总数、均值、中位数、占比、比率、同环比** → **新建度量值（Measure）**，且除法一律用 `DIVIDE(分子, 分母)` 防除零。
- **交叉筛选本质**：点击看板任意柱子或切片器 = 后台向同源表所有图表注入一条隐形 SQL `WHERE`。
- **最惨真翻车红线**：**比率绝不能建列再求和/求平均**（数学上 $\text{AVG}(A/B) \neq \text{SUM}(A)/\text{SUM}(B)$）。

---

## Power-Query接入与验型

- **加载前必做 3 步验型（对齐 Pandas 验尸思维）**：
  1. 核对数值列（售价、车龄、里程）类型是否为整数/小数，防止脏字符导致整列识别为文本（文本无法求均值/中位数）；
  2. 核对日期列格式与主键列无异常空格/重复；
  3. 仅保留分析所需列，明确宽表粒度（每行代表 1 条挂牌车源，非成交订单）。
- 🔗 **跨表直跳**：上游验尸四件套见 [终端防折叠与数据验尸四件套](./pandas_python.md#终端防折叠与数据验尸四件套)｜出厂强校验见 [assert出厂安检门](./pandas_python.md#assert出厂安检门)。

---

## DAX核心心智与高频模板

### 新建列与新建度量值
| 维度 | 新建列（Calculated Column） | 新建度量值（Measure） |
|---|---|---|
| **等价心智模型** | Pandas `df['新列'] = ...` | 带动态 `WHERE` 的 SQL 聚合查询 |
| **计算时机与开销** | 刷新数据时**逐行算死**，占内存，不随切片器重算 | 交互点击时按**当前筛选上下文实时现算**，几乎不占内存 |
| **能否做维度轴** | ✅ **唯一能拖进 X 轴 / 图例 / 切片器 / 筛选器** | ❌ 不能放进分组轴，只能放进“值 / Y 轴 / 卡片图” |
| **适用对象** | `车龄段`、`品牌层级` 等固定离散标签 | 总车源数、均价、中位数、占比、折旧率、环比 |

#### 比率禁建列真翻车案例
- **场景**：计算二手车「豪车占比」（全表 15,233 行）。
- ❌ **误建列**：写行级公式 `豪车占比 = IF(品牌层级="豪车", 1/15233, 0)` 或逐行算比率后拖进图表再求平均 → 在某分组下加总/平均算出荒谬错数 **`0.029`**（因为行级静态分母不随切片器联动，且 $\text{AVG}(A/B) \neq \text{SUM}(A)/\text{SUM}(B)$）。
- ✅ **建度量值**：分子分母分别在当前筛选上下文中先聚合再相除：
  ```dax
  豪车占比 =
  DIVIDE(
      CALCULATE(COUNTROWS(used_cars), used_cars[品牌层级] = "豪车品牌"),
      COUNTROWS(used_cars)
  )
  ```
- 🔗 **跨表直跳**：核心口径计算红线见 [四大高频口径计算防雷](./business_metrics.md#四大高频口径计算防雷)。

### 面试必背六大基础DAX积木

#### 筛选上下文三步引擎
- 每当画布渲染一个卡片数字、柱子或折线点，Power BI 都会走一遍固定 3 步：**① 收集当前位置全部条件（切片器 + X 轴 + 图例 + 交叉点击）→ ② 对原表做隐形 `WHERE` 切出临时小表 → ③ 只对着小表跑公式吐出 1 个值**（而 `CALCULATE` / `ALL` / `ALLEXCEPT` 可以在公式内部主动叠加、覆盖或拆掉外部条件）。

| # | DAX 基础积木 | 等价 SQL / Pandas | 核心职责与适用边界 |
|---|---|---|---|
| **1** | `COUNTROWS(表)` | `COUNT(*)` / `len(df)` | 统计当前小表总行数 |
| **2** | `AVERAGE(表[列])` / `MEDIAN(表[列])` / `SUM(表[列])` | `AVG` / 中位数 / `SUM` | 对当前小表单列聚合；DAX 引用列必须带表名 `表[列]` |
| **3** | `DIVIDE(分子, 分母)` | `1.0 * 分子 / 分母` | 安全除法：切片筛出 0 行（分母为 0）时返回 `BLANK()` 而不报错崩图（第 3 参数可设兜底，但**均价/比率禁盲目补 0**） |
| **4** | `CALCULATE(聚合, 条件1, ...)` | 给聚合套一层 `WHERE` | **DAX 第一王牌**：在当前筛选上下文基础上**叠加或覆盖**新条件后再算聚合 |
| **5** | `IF(条件, A, B)` / `SWITCH(TRUE(), 条件1, 值1, ..., 默认值)` | `CASE WHEN ... THEN ... ELSE ... END` | 多分支离散打标签（多用于**新建列**，如切分 `车龄段`） |
| **6** | `VAR x = ... RETURN ...` + `ALLEXCEPT(表, 表[分组列])` / `ALL(表)` | `WITH CTE AS (... GROUP BY 分组列)` / 窗口 `OVER()` | `VAR` 存中间变量防重复计算；`ALLEXCEPT` 只保留指定列筛选、拆掉其余筛选（按组算全表值）；`ALL(表)` 拆掉全部外部筛选（算全盘份额分母） |

- 🔗 **跨表直跳**：SQL 条件计数与条件均值见 [条件计数与条件均值-CASE-WHEN](./sql.md#条件计数与条件均值-case-when)｜Pandas 多指标聚合见 [多指标命名聚合-groupby-agg](./pandas_python.md#多指标命名聚合-groupby-agg)。

#### DIVIDE防除零与ALL全盘分母
```dax
-- 基础度量值（放卡片图 / Y 轴）
总车源数      = COUNTROWS(car_clean)
平均售价_万   = DIVIDE(AVERAGE(car_clean[selling_price]), 10000)
售价中位数_万 = DIVIDE(MEDIAN(car_clean[selling_price]), 10000)
平均车龄      = AVERAGE(car_clean[vehicle_age])
自动挡占比    = DIVIDE(
                    CALCULATE(COUNTROWS(car_clean), car_clean[transmission_type] = "Automatic"),
                    COUNTROWS(car_clean)
                )
全盘车源份额  = DIVIDE(COUNTROWS(car_clean), CALCULATE(COUNTROWS(car_clean), ALL(car_clean)))
```
- **❌ 错法 vs ✅ 正解**：
  - ❌ 用 `分子 / 分母` 裸除（遇到某切片组合 0 台车报 `Infinity`）；❌ 写 `AVERAGE([selling_price])` 省略表名易在多表模型混淆；❌ 在需要动态随切片重算的全盘份额里把分母写死成常量 `15233`（数据一刷新就错）；
  - ✅ 除法一律 `DIVIDE()`、引用列统一带表名、全盘分母用 `CALCULATE(COUNTROWS(表), ALL(表))` 随数据刷新自动适配。
- 🔗 **跨表直跳**：SQL 全盘份额 `OVER()` 与 `1.0 *` 见 [先聚合再开窗算全局与累计占比](./sql.md#先聚合再开窗算全局与累计占比)｜均价禁补零边界见 [LEFT-JOIN外层补零与均价禁补零](./sql.md#left-join外层补零与均价禁补零)。

#### SWITCH多分支新建列
```dax
-- 多分支新建列（放 X 轴 / 图例 / 切片器）
车龄段 =
SWITCH(
    TRUE(),
    car_clean[vehicle_age] <= 3, "0-3年准新车",
    car_clean[vehicle_age] <= 7, "4-7年主流车",
    "8年以上老车"
)
```
- 🔗 **跨表直跳**：Pandas 分箱打标见 [分箱cut与时间dt处理](./pandas_python.md#分箱cut与时间dt处理)｜SQL 条件打标见 [条件计数与条件均值-CASE-WHEN](./sql.md#条件计数与条件均值-case-when)。

### 动态品牌分层-CALCULATE-ALLEXCEPT
- **`CALCULATE(聚合表达式, 筛选条件)`**：给聚合函数临时塞入/覆盖 `WHERE` 条件。
- **新建列中按组算全表均值回贴每行（动态品牌层级）**：
  ```dax
  -- 底层逻辑：ALLEXCEPT 剥离当前行除「品牌」外的全部行上下文，等价于 SQL 按 brand GROUP BY 求均价再回贴每行
  品牌层级 =
  VAR BrandAvg =
      CALCULATE(
          AVERAGE(used_cars[selling_price_wan]),
          ALLEXCEPT(used_cars, used_cars[brand])
      )
  RETURN
      IF(BrandAvg >= 190, "豪车品牌", "普通品牌")
  ```
- **❌ 边界陷阱**：严禁写成 `IF(used_cars[selling_price_wan] >= 190, "豪车", "普通")`（按单车售价因变量一刀切会导致老豪车跌破 190 万跨组跳入普通车，引发截断偏差）。
- 🔗 **跨表直跳**：SQL 窗口与分组打标见 [聚合与CASE-WHEN嵌套方向](./sql.md#聚合与case-when嵌套方向) 与 [窗口函数与高频母题](./sql.md#窗口函数与高频母题)｜Pandas 同构写法见 [分组均值回贴原表-transform](./pandas_python.md#分组均值回贴原表-transform)｜业务防截断偏差见 [禁拿因变量切分组防截断偏差](./business_metrics.md#禁拿因变量切分组防截断偏差)。

---

## 看板交互与口径对齐

1. **一页一个核心业务问题**：每页看板必须能直接支撑 3 行生产级业务闭环（如第 1 页总览与右偏、第 2 页渠道与辛普森悖论破案、第 3 页剥离豪车真实折旧曲线）。
2. **数值 100% 对齐底层 SQL**：每做出一页看板，关键 KPI（如 `15,233` 车源、均值 `77.5` vs 中位数 `55.7` 万、Dealer 占 `62%`）必须与 SQL 查询结果逐项核对一致，防 DAX 上下文写偏或筛选器残留。
3. **交叉筛选破案套路**：点击“5 座自动挡”切片后，同页卡片图“豪车占比”从 `14.95%` 跳至 `33.11%`，一秒把表象溢价拆解到结构混杂根因。
- 🔗 **跨表直跳**：辛普森悖论破案见 [辛普森悖论与结构性混杂](./business_metrics.md#辛普森悖论与结构性混杂)｜异动结构验证见 [异动排查三步法先数后业](./business_metrics.md#异动排查三步法先数后业)。

---

## Excel实战速查

- *(规划于 M12.5 `01/18–01/19` JIT 补齐：数据透视表、`XLOOKUP`、`SUMIFS`/`COUNTIFS`、条件格式与多表核对，届时按同模板增量写入)*

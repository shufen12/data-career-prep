# SQL 实战速查（核心机制 · 高频母题 · MySQL/SQLite 防雷）

> **返回总导航**：[_index.md](./_index.md) ｜ **零剧透错题重刷**：[mistake_log.md](../mistake_log.md)
> **刷题 ROI 滤镜**：数分/智驾岗 90%+ 考复杂 `SELECT`（聚合/连接/子查询/CTE/窗口）；纯建表/视图/外键 DDL 题扫过即跳，主攻牛客《SQL 大厂面试真题》+ 力扣 `SQL 50`。

## 三分钟考前速览

> **本表秒跳**：[单表与CASE-WHEN](#条件计数与条件均值-case-when) ｜ [JOIN防坑](#join与left-join防坑) ｜ [自连接5场景](#自连接五大场景与窗口选型) ｜ [NOT-EXISTS原理](#not-in遇null全灭与not-exists) ｜ [CTE铁律](#cte语法铁律-with) ｜ [排名与TopN](#分组topn) ｜ [累计占比](#先聚合再开窗算全局与累计占比) ｜ [LAG/首行/首尾差](#相邻差首行基准与首尾总差) ｜ [连续分桶](#连续断签分桶-gaps-and-islands) ｜ [MySQL时间全集](#mysql时间日期计算全集) ｜ [绝对值与强转整型](#绝对值强转整数与取整边界) ｜ [排雷表](#sql作用域与报错排雷表)

- **书写顺序**：`SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY → LIMIT`
- **底层逻辑执行顺序（解释 90% 报错）**：
  ```text
  FROM / JOIN  →  WHERE  →  GROUP BY  →  HAVING  →  SELECT（含 OVER() 与 AS 别名）  →  DISTINCT  →  ORDER BY  →  LIMIT
  ```
- **复杂 SQL 五步搭乐高法**：① 定最终粒度（每行代表什么）→ ② 内层 CTE 洗脏表/过滤候选池 → ③ 关联维表（多表先去重防膨胀）→ ④ 聚合或开窗 → ⑤ 外层筛选、排序、算占比与兜底。
- **Top 5 致命红线（提交前 5 秒必扫）**：
  1. `GROUP BY` 分组列必须同步放进中间 CTE 的 `SELECT`（防丢维度）；
  2. Top-N 候选池条件与升序 `ROW_NUMBER` 的 `IS NOT NULL` 必须前置内层 `WHERE`；
  3. 反向排除一律用 `NOT EXISTS`（严禁裸写 `NOT IN` 防 `NULL` 全灭 0 行）；
  4. 条件均值 `AVG(CASE WHEN ... END)` 严禁写 `ELSE 0`；除法一律 `1.0 * 分子 / 分母`；
  5. 多表必锁业务主键；1:N 关联算均值先去重防膨胀；`LEFT JOIN` 补 0 放外层且均价禁补 0；`INNER JOIN` 不滤非键 `NULL`。

---

## 单表筛选与聚合

### 单表筛选铁律
- 判等用单等号 `=`（无 `==`），字符串和日期值统一加单引号 `'2024-01-01'`；判空只能写 `IS NULL` / `IS NOT NULL`（禁写 `= NULL`）。
- `AND` 优先级高于 `OR`，混用必须给 `OR` 套括号：`WHERE (a = 1 OR a = 2) AND b > 0`。
- `BETWEEN a AND b` 包含两端；`DISTINCT` 紧跟 `SELECT` 只写一次，对后面**全部列的组合**去重。

### WHERE与HAVING及COUNT差异
- **`WHERE`**：分组**前**筛原始行，严禁写聚合函数或 `SELECT` 别名。
- **`HAVING`**：分组**后**筛统计组，专放聚合条件（如 `HAVING COUNT(*) >= 10`）。
- **`COUNT(*)` / `COUNT(1)`** 数总行数（含 `NULL`）；**`COUNT(col)`** 只数非空行；`SUM`/`AVG` 自动跳过 `NULL`。
- **`UV`（去重人数）不可跨组相加铁律**：求全店/大盘客单价或总人数时，严禁先按商品/渠道 `GROUP BY` 算 `COUNT(DISTINCT user_id)` 再在外层 `SUM(user_cnt)`（同一用户跨多个商品会被重复计为多人），必须在最终目标粒度（如全盘无 `GROUP BY`）一次性 `COUNT(DISTINCT user_id)`。
- **MySQL 严格模式（`ONLY_FULL_GROUP_BY`）**：`SELECT` 中凡未套聚合函数的列或表达式，必须与 `GROUP BY` 完全一致。
- **聚合与取整内外层顺序**：`SUM(FLOOR(x))`（单次达标、零头不跨次累计）≠ `FLOOR(SUM(x))`（多次零头合并后取整），审题必核「单次」还是「累计」。

### 条件计数与条件均值-CASE-WHEN
```sql
SELECT brand,
       COUNT(*) AS car_cnt,
       SUM(CASE WHEN transmission_type = 'Automatic' THEN 1 ELSE 0 END) AS auto_cnt,
       ROUND(1.0 * SUM(CASE WHEN transmission_type = 'Automatic' THEN 1 ELSE 0 END) / COUNT(*), 4) AS auto_rate,
       ROUND(AVG(CASE WHEN transmission_type = 'Automatic' THEN selling_price END), 0) AS auto_avg_price
FROM used_cars
GROUP BY brand;
```
- **❌ 错法 vs ✅ 正解**：
  - ❌ `AVG(CASE WHEN is_lux = 1 THEN price ELSE 0 END)` → 把非豪车硬塞 `0` 进分母，拉低均价；
  - ✅ 省略 `ELSE`（默认返回 `NULL`），`AVG()` 自动跳过 `NULL` 不计入分母；
  - ✅ **同组条件占比单层秒杀**：求「各部门加班人数占该部门总人数比例」这类题，直接单层 `SUM(CASE WHEN 条件 THEN 1 ELSE 0 END) / COUNT(*)`，**0% 组天然保留且不用双 CTE + `LEFT JOIN` + `COALESCE`**（若写成双 CTE 再 `INNER JOIN` 会直接吞掉 0% 部门）。
- 🔗 **跨表直跳**：Pandas 多指标聚合见 [多指标命名聚合-groupby-agg](./pandas_python.md#多指标命名聚合-groupby-agg)｜Pandas 分箱打标见 [分箱cut与时间dt处理](./pandas_python.md#分箱cut与时间dt处理)｜DAX 多分支打标见 [SWITCH多分支新建列](./bi_excel.md#switch多分支新建列)｜DAX 6 大基础积木见 [面试必背六大基础DAX积木](./bi_excel.md#面试必背六大基础dax积木)。

#### 聚合与CASE-WHEN嵌套方向
- **先逐行筛选再求均值**：`AVG(CASE WHEN 条件 THEN col END)`（算子集均价）；
- **先分组求均值再打标签**：`CASE WHEN AVG(col) >= 190 THEN '豪车' ELSE '普通' END`（按品牌均价动态分层，防截断偏差）。
- 🔗 **跨表直跳**：DAX 同构写法见 [动态品牌分层-CALCULATE-ALLEXCEPT](./bi_excel.md#动态品牌分层-calculate-allexcept)｜业务原理见 [禁拿因变量切分组防截断偏差](./business_metrics.md#禁拿因变量切分组防截断偏差) 与 [辛普森悖论与结构性混杂](./business_metrics.md#辛普森悖论与结构性混杂)。

#### 环比公式与括号红线
- 固定公式：`ROUND(100.0 * (本期 - 上期) / 上期, 2)`——分子必加括号，分母必为上期基期。
- 🔗 **跨表直跳**：相对差值分母基准防雷见 [相对差值分母基准与右偏](./business_metrics.md#相对差值分母基准与右偏)。

---

## 多表连接与自连接

### JOIN与LEFT-JOIN防坑
1. **同名列必带前缀**：`a.car_id`、`b.car_id`，且联表必锁**业务主键**（复合关联如员工号 + 日期缺一不可）。
2. **`LEFT JOIN` 右表条件放错 `WHERE` 会退化**：
   - ❌ `LEFT JOIN b ON a.id = b.id WHERE b.type = 'X'` → 把右表未匹配的 `NULL` 行全删光，悄悄变成 `INNER JOIN`；
   - ✅ 只拼右表部分行时条件写进 `ON`（`ON a.id = b.id AND b.type = 'X'`）。
3. **`INNER JOIN` 只滤连接键，不滤非键列 `NULL`**：右表关联上了但某指标列是 `NULL`，必须显式加 `WHERE b.metric IS NOT NULL`。
4. **竖向拼表**：`UNION ALL` 不去重、速度快（工程首选）；`UNION` 自动去重（要求上下列数一致）。

#### 脏维表先去重防行数暴涨
```sql
WITH clean_cfg AS (
    SELECT car_id, hw_ver FROM (
        SELECT UPPER(TRIM(car_id)) AS car_id, hw_ver,
               ROW_NUMBER() OVER(PARTITION BY UPPER(TRIM(car_id)) ORDER BY updated_at DESC) AS rn
        FROM raw_cfg
    ) t WHERE rn = 1
)
SELECT f.car_id, COALESCE(c.hw_ver, 'UNKNOWN') AS hw_ver
FROM road_frames AS f
LEFT JOIN clean_cfg AS c ON f.car_id = c.car_id;
```
- 🔗 **跨表直跳**：Pandas 横向合并防暴涨 `assert` 见 [宽长表变形与多表合并-concat-merge](./pandas_python.md#宽长表变形与多表合并-concat-merge)｜智驾多表联表见 [nuScenes五表与Corner-Case挖掘](./ad_nuscenes.md#nuscenes五表与corner-case挖掘)。

#### LEFT-JOIN外层补零与均价禁补零
- **左表主权**：`LEFT JOIN` 后 `SELECT` 的主体主键必须取**左表列**（取右表列会导致未命中行连 ID/品牌名都变 `NULL`）；
- **外层兜底与 `NULL` 传染**：`NULL` 是在左连接后才产生的，在右表 CTE 里 `COALESCE` 无效；且 SQL 中 **`数字 + NULL = NULL`**（如 `u.point + d1.add` 会直接吞掉原积分），故计数、占比、加减运算一律在**外层**写 `COALESCE(右表列, 0)`；
- **均价严禁补 0**：无供给/无交易应留 `NULL`，补 0 会把均值拉崩。
- 🔗 **跨表直跳**：DAX 除零兜底边界见 [DIVIDE防除零与ALL全盘分母](./bi_excel.md#divide防除零与all全盘分母)｜口径边界见 [挂牌口径边界与假精度红线](./business_metrics.md#挂牌口径边界与假精度红线)。

#### 一对多关联算均值防膨胀
- **粒度先审公理**：任何 `JOIN` 前先问「左表 1 行代表谁？右表 1 行代表谁？」——
  - **细连粗（N:1 挂属性，星型模型公理）**：细粒度事实表（如行程表）连粗粒度维度/汇总表（如车辆表），**按粗表唯一主键关联**行数不膨胀（输出仍为细粒度）；但若要对**粗表数值做 `SUM/AVG`**（如原积分/用户均龄），绝不能在细表上聚合，必须先把细表按粗表主键 `GROUP BY` 升维成 1:1 再连；
  - **半连接安检门（`IN` / `EXISTS`）**：`JOIN` 是乘法器，而 `IN` / `EXISTS` 只做真假放行（哪怕子查询未去重也**绝不复制行**）；仅需另一表“资格白名单”且不取其字段时首选 `WHERE id IN (...)` 或 `EXISTS`；
  - **双明细表（N:M）求日指标/转化率**：严禁细粒度直连（3 次访问 × 2 笔订单会爆成 6 行致金额放大 3 倍、访问放大 2 倍）或 `AVG(A/B)`，必须**各自独立按天 `GROUP BY DATE(...)` 升维成「1 天 1 行」**，再以分母全集做左表 `LEFT JOIN ON date`（`COALESCE(分子, 0)`）；
  - **三表三角闭环关联必锁双外键**：如 `a(作者, 粉丝)` + `b(作者, 内容)` + `c(内容, 粉丝)`，连表 `c` 时必须**同时锁齐双键** `ON c.fans_id = a.fans_id AND c.content_id = b.content_id`（漏锁内容键会把粉丝看他人文章的行为跨作者串台并按文章数倍增膨胀）；反连接排重时直查明细表且必锁**主键 ID**（禁多余连表或按可重复的名称列排重）。
- 🔗 **跨表直跳**：数学红线 $\text{AVG}(A/B) \neq \text{SUM}(A)/\text{SUM}(B)$ 见 [比率禁建列真翻车案例](./bi_excel.md#比率禁建列真翻车案例)。

### 自连接五大场景与窗口选型
- **必须 / 适用自连接（5 大场景）**：
  1. **上下级指向**：`e.mgr_id = m.emp_id`；
  2. **精准日历跨度留存**：`DATEDIFF(b.dt, a.dt) = 1`（比 `LAG` 更稳，防中间漏登录天数错位）；
  3. **MySQL 同表删重**：`DELETE t1 FROM t t1 JOIN t t2 ON t1.k = t2.k AND t1.id > t2.id`；
  4. **同组两两无序组合**：`a.item < b.item`（防 `(A,B)` 与 `(B,A)` 镜像重复）；
  5. **时间区间重叠检测**：`a.start_t < b.end_t AND a.end_t > b.start_t`。
- **优先窗口函数**：分组 Top-N、累计汇总、相邻行对比（自连接不等值易 $O(N^2)$ 膨胀）。

---

## 子查询与CTE

### 四类子查询与SELECT1
| 类型 | 位置 | 返回形态 | 能否写 `SELECT 1` | 典型用途 |
|---|---|---|---|---|
| 标量子查询 | `WHERE col > (...)` | 1 行 1 列单值 | ❌ 否 | 高于全表均值 |
| `IN` 列表子查询 | `WHERE col IN (...)` | 1 列名单（须与外层同编号） | ❌ 否 | 属于指定部门 |
| **`EXISTS` / `NOT EXISTS`** | `WHERE [NOT] EXISTS (...)` | 真假开关（≥1 行即真） | **✅ 唯一主场** | 反向排除 / 多条件存在性 |
| 派生表 | `FROM (...) AS t` | 临时表（必须起别名） | ❌ 否 | 过滤窗口结果 |

### NOT-IN遇NULL全灭与NOT-EXISTS
```sql
-- ✅ 反向排除唯一推荐写法（完全免疫 NULL，且支持多条件关联）
SELECT e.emp_id, e.name
FROM employees AS e
WHERE NOT EXISTS (
    SELECT 1 FROM bonus AS b WHERE b.emp_id = e.emp_id
);
```
- **底层三值逻辑原理**：若 `bonus.emp_id` 含 `('E01', NULL)`，`emp_id NOT IN ('E01', NULL)` 展开为 `emp_id != 'E01' AND emp_id != NULL`。在 SQL 三值逻辑中任何值 `!= NULL` 都是 `UNKNOWN`，`TRUE AND UNKNOWN = UNKNOWN`，`WHERE` 只放行 `TRUE`，导致**整条查询直接返回 0 行**。
- 🔗 **跨表直跳**：Pandas 空值过滤防误杀见 [合法空值通行证与先删后填](./pandas_python.md#合法空值通行证与先删后填)｜智驾 `min_ttc` 空值防雷见 [min-ttc合法空值避坑](./ad_nuscenes.md#min-ttc合法空值避坑)。

### CTE语法铁律-WITH
```sql
WITH step1 AS (
    SELECT DISTINCT UPPER(TRIM(car_id)) AS car_id, hw_version FROM raw_car_cfg
),
step2 AS (
    SELECT f.car_id, c.hw_version, f.ego_speed,
           LAG(f.ego_speed) OVER(PARTITION BY f.car_id ORDER BY f.frame_id) AS prev_speed
    FROM road_frames f LEFT JOIN step1 c ON f.car_id = c.car_id
)
SELECT car_id, hw_version, ROUND(prev_speed - ego_speed, 2) AS speed_drop
FROM step2 WHERE prev_speed IS NOT NULL AND prev_speed - ego_speed > 20
ORDER BY speed_drop DESC LIMIT 10;
```
1. 整条 SQL 顶部**只写 1 个 `WITH`**，多个 CTE 用英文逗号 `,` 分隔；
2. **最后一个 CTE 的 `)` 后面绝不加逗号**，紧跟主查询 `SELECT`；
3. **中间 CTE / 子查询内不带 `LIMIT` 的 `ORDER BY` 毫无意义**（会被优化器丢弃），`ORDER BY` 只放最外层、`LIMIT` 前或 `OVER()` 内；遇 MySQL 严格模式 `SELECT DISTINCT col1 ... ORDER BY col2` 报错时，用 CTE `SELECT DISTINCT col1, col2` 过渡，再在最外层 `SELECT col1 ... ORDER BY col2`。
- 🔗 **跨表直跳**：Python 落库建表见 [Python-sqlite3持久化建库](./pandas_python.md#python-sqlite3持久化建库)｜确定性 SQL 喂给 LLM 架构见 [确定性计算与LLM解耦](./ad_nuscenes.md#确定性计算与llm解耦)。

---

## 窗口函数与高频母题

> **心智模型**：`GROUP BY` 把每组压扁成 1 行；`函数() OVER(PARTITION BY ... ORDER BY ...)` **保留全部原始明细行**，在每行右侧贴出算好的窗口列。
> **顺序铁律**：若同一层同时写了 `GROUP BY` 和 `OVER()`，先执行 `GROUP BY` 聚合，再对聚合结果行开窗（窗口内可包聚合如 `SUM(sales)`）。
> 🔗 **跨表直跳**：Pandas 不压扁回贴原表见 [分组均值回贴原表-transform](./pandas_python.md#分组均值回贴原表-transform)｜DAX 同构写法见 [动态品牌分层-CALCULATE-ALLEXCEPT](./bi_excel.md#动态品牌分层-calculate-allexcept)。

### 三大排名函数速辨
（以 `100, 100, 90, 80` 降序为例）

| 函数 | 输出序号 | 核心特点 | 适用场景与避坑边界 |
|---|---|---|---|
| `ROW_NUMBER()` | `1, 2, 3, 4` | 不并列、连续 | **强去重**（`rn = 1`）、分页、严格取 N 行；同值需补第二排序键，**禁用于含并列的第 N 高** |
| `RANK()` | `1, 1, 3, 4` | 并列、**跳号** | 体育占位排名；**注意 `rk = 2` 遇并列第 1 会查空** |
| `DENSE_RANK()` | `1, 1, 2, 3` | 并列、**不跳号** | **求第 N 高 / 第 N 晚数值对应的全部记录**（如第 2 高薪水、倒数第 3 入职） |

- **`PARTITION BY` 铁律**：全表统一排名**不写** `PARTITION BY`；严禁把唯一主键放进 `PARTITION BY`（每组 1 行，名次恒为 1）；**允许并列（`RANK`/`DENSE_RANK`）**时窗内 `ORDER BY` 禁塞唯一主键自毁并列（同分次键放外层）；**不允许并列（`ROW_NUMBER`）**时只要存在同分，**决胜次键必须写进 `OVER(ORDER BY ...)` 内部**（写在外层 `ORDER BY` 救不回已盖章的随机名次）。

### 分组TopN
```sql
WITH ranked AS (
    SELECT dept_id, emp_id, salary,
           DENSE_RANK() OVER(PARTITION BY dept_id ORDER BY salary DESC) AS rk
    FROM employees
    WHERE salary IS NOT NULL   -- ⚠️ 候选池过滤与去空必须前置内层 WHERE！
)
SELECT dept_id, emp_id, salary
FROM ranked WHERE rk <= 3
ORDER BY dept_id ASC, salary DESC, emp_id ASC;
```
- **4 要素自检**：`PARTITION BY` 分组列 / 主排序升降序 / 同分次键放外层 / 候选池过滤前置内层（全局前 N 直接 `ORDER BY ... LIMIT N`，无需开窗）。
- 🔗 **跨表直跳**：Pandas 去重保最新见 [去重保最新与安全转类型](./pandas_python.md#去重保最新与安全转类型)｜极值 Top 20 排查见 [异动排查三步法先数后业](./business_metrics.md#异动排查三步法先数后业)。

### 先聚合再开窗算全局与累计占比
```sql
WITH stat AS (
    SELECT brand, COUNT(*) AS cnt FROM used_cars GROUP BY brand
)
SELECT brand, cnt,
       ROUND(1.0 * cnt / SUM(cnt) OVER(), 4) AS market_share,
       ROUND(1.0 * SUM(cnt) OVER(ORDER BY cnt DESC ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)
             / SUM(cnt) OVER(), 4) AS cum_share
FROM stat ORDER BY cnt DESC;
```
- **口径与精度铁律**：
  - `1.0 *` 必须放最前面（SQLite/PG 整数除法砍小数，反写成 `a / b * 1.0` 会先归 0 救不回）；
  - 显式写 `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`，防默认 `RANGE` 把并列值打包累加；
  - 窗口写在内层 CTE（关联/筛选前）算**全盘份额**，写在外层算**子集内部占比**。
- 🔗 **跨表直跳**：DAX 全盘份额分母 `ALL(表)` 与安全除法见 [DIVIDE防除零与ALL全盘分母](./bi_excel.md#divide防除零与all全盘分母)｜扫份额集中度见 [先扫三眼找重点](./business_metrics.md#先扫三眼找重点)。

### 相邻差首行基准与首尾总差

#### 相邻单步差与环比-LAG
- 同组相邻一步变化或相邻期环比：用 `LAG(col, 1) OVER(PARTITION BY grp ORDER BY t)` / `LEAD(...)`。
- 🔗 **跨表直跳**：Pandas 同构滑窗见 [多车分车滑窗-rolling](./pandas_python.md#多车分车滑窗-rolling)｜智驾急减速场景见 [核心指标口径与警戒线](./ad_nuscenes.md#核心指标口径与警戒线)。

#### 首行基准广播-FIRST-VALUE
- 如以 0 年车龄为基准算各年残值率：用 `FIRST_VALUE(avg_price) OVER(PARTITION BY fuel ORDER BY age ASC)`；
- ❌ 严禁用单行 `CASE WHEN age = 0 THEN price END` 当分母，否则 1–10 年全为 `NULL`。
- 🔗 **跨表直跳**：残值率与累计折旧率口径见 [百分点与百分比及残值率折旧率](./business_metrics.md#百分点与百分比及残值率折旧率)。

#### 首尾总差双CTE列等列匹配
- 求「入职至今 / 首尾总变化」❌ **严禁用 `LAG()`**（`LAG` 只算相邻一步）；
- ✅ 拆两份 CTE（初始态 + 当前态）按主键 `JOIN` 横向相减；每人入职日不同时直接**列等列**匹配 `sa.from_date = em.hire_date`（存在首条晚于入职日的脏数据时，兜底按 `from_date` 升序 `ROW_NUMBER() = 1`）。

### 连续断签分桶-Gaps-And-Islands
- **审题第一眼必看表粒度**：
  - 一行自带起止时间（如入住日 + 离店日）→ 直接 `DATEDIFF(checkout, checkin)`，**别机械套分桶**；
  - 一天一行明细（可能同天多次、带时分秒）→ 走下面标准 4 步分桶：
```sql
WITH dedup AS (
    -- 1. 人天去重 + 截纯日期（带时分秒必先 DATE()，否则虚拟起点被打散！）
    SELECT DISTINCT user_id, DATE(login_time) AS dt
    FROM user_login
    WHERE login_time >= '2024-01-01' AND login_time < '2025-01-01'
),
grouped AS (
    -- 2. 日期减去组内连续序号 = 同段连续登录共享同一个虚拟起点（开窗明细层禁加 GROUP BY）
    SELECT user_id, dt,
           DATE_SUB(dt, INTERVAL ROW_NUMBER() OVER(PARTITION BY user_id ORDER BY dt) DAY) AS grp_base
    FROM dedup
),
streaks AS (
    -- 3. 按 (人, 虚拟起点) 聚合算每段连续天数（禁对 grp_base 做 DISTINCT 自杀计数）
    SELECT user_id, grp_base, COUNT(*) AS consec_days
    FROM grouped GROUP BY user_id, grp_base
)
-- 4. 取每人最长连续天数（或 WHERE consec_days >= 3 后对 user_id 去重）
SELECT user_id, MAX(consec_days) AS max_consec_days
FROM streaks GROUP BY user_id;
```
- **分桶两大高频漏写雷**：① 第 2 步开窗**必写 `PARTITION BY user_id`**（漏写会让全表所有用户混排 `1,2,3...` 彻底算废）；② 第 4 步取每人最长段直接 `GROUP BY user_id` + `MAX(consec_days)`（禁写 `RANK() = 1`，否则同一用户有两段并列最长时会吐出重复行）。

---

## MySQL时间字符串与引擎铁律

### MySQL时间日期计算全集
（❌ 严禁直接 `dt2 - dt1`）

| 业务场景                  | 正确写法                                                               | 方向与避坑边界                                                                                                                             |
| --------------------- | ------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------- |
| **满整周期差（截断小数）**       | `TIMESTAMPDIFF(YEAR\|MONTH\|DAY\|HOUR\|MINUTE\|SECOND, 早, 晚)`      | **顺着写 `(早, 晚)`**；`YEAR` 算实岁，`HOUR` 会砍掉分钟小数                                                                                          |
| **精确小数时长**            | `TIMESTAMPDIFF(SECOND, 早, 晚) / 3600.0`（小时）或 `/ 60.0`（分钟）           | 先算最细单位再除换算系数                                                                                                                        |
| **自然日差（不管时分秒）**       | `DATEDIFF(晚, 早)`                                                   | **倒着写 `(晚, 早)`**，次日留存/连续登录首选                                                                                                        |
| **自然年 / 自然月差**        | `YEAR(晚)-YEAR(早)`；`(YEAR(晚)-YEAR(早))*12 + (MONTH(晚)-MONTH(早))`     | **禁直接 `MONTH(晚)-MONTH(早)`**，跨年必出负数（也可用 `PERIOD_DIFF`）                                                                               |
| **日期加减**              | `DATE_ADD(dt, INTERVAL n DAY)` / `DATE_SUB(dt, INTERVAL n MONTH)`  | 推算前/后 N 天/月/年                                                                                                                       |
| **提取与格式化**            | `YEAR(dt)` / `MONTH(dt)` / `DATE(dt)` / `DATE_FORMAT(dt, '%Y-%m')` | 按“天”比较首选 `DATE(dt) = '2024-01-01'`（防 `DATE_FORMAT` 漏横杠错配）；4 位年份必用**大写 `%Y`**；24 小时为 `%H`、分钟为 `%i`（原生时间戳排序/比较**勿多余转 `DATE_FORMAT`**） |
| **`DATETIME` 锁整年/整月** | `WHERE dt >= '2024-01-01' AND dt < '2025-01-01'`                   | 左闭右开，防 `BETWEEN '2024-12-31'` 漏掉最后一天非零点记录                                                                                           |
| **时段区间重叠万能公式** | `WHERE out_time >= '23:00:00' AND in_time <= '24:00:00'` | **正面筛闭区间交集**（全包早进晚出/全程覆盖/踩边界）；严禁 `BETWEEN '23:00' AND '00:00'` 反向 0 行，亦禁绕道 `NOT EXISTS` 误杀跨时段重进用户 |
| **禁直减 `DATETIME` 雷区** | `TIMESTAMPDIFF(SECOND, start_time, submit_time)` | ❌ `submit_time - start_time` 会按十进制大整数假减（`'10:00:00'-'09:59:00' = 4100` 而非 `60` 秒），跨小时/跨天必炸 |

### 绝对值强转整数与取整边界
- **绝对值 `ABS(x)` 内外层红线**：求“两时间差绝对值的平均值”时，`ABS(...)` **必须套在 `AVG(...)` 里面**——`AVG(ABS(TIMESTAMPDIFF(SECOND, t1, t2)))`（放外面会让一正一负先互相抵消！）。
- **真正转整型 `CAST(... AS SIGNED)` vs `ROUND(..., 0)`**：
  - ❌ `ROUND(AVG(...), 0)`：只把小数位四舍五入，但底层类型仍是小数/浮点，MySQL 判题器常输出 **`60.000`** 导致「要求以整数形式返回」翻车；
  - ✅ `CAST(AVG(...) AS SIGNED)`（或 `UNSIGNED`）：真正强转为整数类型，MySQL 自带四舍五入且稳定输出纯整数 **`60`**（截断小数不四舍五入才用 `FLOOR()` / `TRUNCATE(x, 0)`）。
- **日期隐形暗雷复核**：
  - ❌ `DATE(d2) - DATE(d1)`：同月碰巧对，跨月变成整数相减 **`20220701 - 20220630 = 71` 天** → 算天数差一律用 **`DATEDIFF(d2, d1)`**；
  - ❌ `WHERE DATE(dt) >= 2022-06-12`（漏单引号）：MySQL 当算术减法算成 `2004` → 日期常量**永远加单引号** `'2022-06-12'`；
  - ✅ 见「每组最早 / 最大且允许并列」直接上 **`RANK() OVER(PARTITION BY 组 ORDER BY 原生时间列)`**（`WHERE rk = 1`），勿绕 `MIN + GROUP BY` 自连。
- 🔗 **跨表直跳**：Pandas 类型安全转换见 [去重保最新与安全转类型](./pandas_python.md#去重保最新与安全转类型)｜分组并列排名见 [分组TopN](./sql.md#分组topn)。

### 字符串拼接包含匹配与DELETE铁律
- **跨库拼接**：MySQL 用 `CONCAT_WS(' ', a, b)`（自动跳过 `NULL`；`CONCAT` 遇 `NULL` 全灭，且 MySQL 默认 `||` 是逻辑 `OR`）；SQLite 无 `CONCAT`，用 `a || ' ' || b`。
- **逗号拼接多值列求“包含”**：禁写 `=`；通用 `LIKE '%目标%'`；防 `course30` 前缀误伤时 MySQL 用 `FIND_IN_SET('目标', REPLACE(col, ' ', '')) > 0`。
- **百分数排序坑**：`CONCAT(ROUND(100.0 * a / b, 1), '%')` 变成字符串，`'66.7%' > '100.0%'`；`ORDER BY` **必须按原始数值表达式排**。
- **`DELETE` 黑名单思维 & MySQL 同表删改禁令**：
  - `SELECT` 匹配 = 留下；`DELETE` 匹配 = 拉进黑名单删掉，未命中行自动保留；
  - MySQL 禁止在 `DELETE/UPDATE` 的子查询里直接扫描正在修改的同一张表 → 改用**自连接删除**或外包一层派生表 `FROM (SELECT ... FROM t) AS tmp`。

---

## SQL作用域与报错排雷表

| 报错现象 / 踩坑表现 | 真正原因 | 正确改法 |
|---|---|---|
| 同层刚写 `AS prev`，下一行 `prev - cur` 报错 | 同层 `SELECT` 所有列同时计算，不能互引别名 | 内层只算 `prev`，差值放外层 `SELECT` |
| `WHERE` 里用 `SELECT` 别名或 `ROW_NUMBER()` 报错 | `WHERE` 早于 `SELECT` 执行，别名/名次未生成 | 写原公式，或用 CTE / `FROM (...) AS t` 套壳后在外层筛 |
| 升序 Top-N 外层加 `IS NOT NULL` 变 0 行 | SQLite 升序 `NULL` 排最前，已抢走 `rn=1,2` | `IS NOT NULL` 必须写进开窗内层 `WHERE` |
| 派生表括号内写 `t.col` 或括号外写 `a.col` | 括号内外作用域隔离 | 括号内只认 `a/b`，出括号只认 `t` |
| `ORDER BY t.speed_drop DESC` 报找不到列 | `speed_drop` 在最外层定义，不在 `t` 里 | 直接写 `ORDER BY speed_drop DESC` |
| `WHERE car_id IN (SELECT city ...)` 查出 0 行 | `IN` 左右业务编号类型不匹配 | 保证里外同编号：`car_id IN (SELECT car_id ...)` |
| `LEFT JOIN` 后主表行数暴涨 | 右表连接键未去重，发生 1:N 笛卡尔膨胀 | 右表先 `DISTINCT` 或 `ROW_NUMBER()=1` 去重再连 |
| `SELECT` 散列与 `GROUP BY` 混用报错 | 分组压扁成 1 行，非分组散列无确定值 | `SELECT` 只留 `GROUP BY` 列与聚合函数 |
| `NOT IN (SELECT ...)` 查出 0 行 | 子查询含 `NULL` 触发三值逻辑 `UNKNOWN` | 一律改 `NOT EXISTS (SELECT 1 FROM ... WHERE ...)` |
| 占比 / 均率结果全变 `0` | 整数 ÷ 整数截断小数（或误写 `a / b * 1.0`） | 除法最前加 `1.0 *`：`1.0 * 分子 / 分母` |
| 占比列每个分组全算成 `1.0`（加总超 100%） | 外层写普通 `SUM()` 又多写 `GROUP BY` 形成单行孤组自除 | 删多余 `GROUP BY`，改窗口 `SUM(col) OVER()`（全盘口径放过滤前内层） |
| `WHERE (SELECT COUNT(*) ... GROUP BY ...)` 变 0 行 | 误把分组筛选写进 `WHERE` 标量子查询（只取第 1 组值判 False） | 删子查询，直接在 `GROUP BY` 后用 `HAVING COUNT(*) >= N` |
| `ROUND(AVG(...), 0)` 仍输出 `60.000` 判错 | `ROUND(..., 0)` 不改底层小数类型，判题按浮点打印 | 要求整数输出时改 `CAST(AVG(...) AS SIGNED)` |
| `DATE(d2) - DATE(d1)` 跨月炸成 71 天 / `2022-06-12` 变 `2004` | 日期直接相减按整数减；日期漏引号被当算术减法 | 天数差必用 `DATEDIFF(d2, d1)`；日期值必加单引号 `'2022-06-12'` |
| 问“同一 `order_id` 下平均间隔”却误加 `GROUP BY order_id` | 把两表配对关联条件误当成输出分组粒度 | 核对示例输出列与行数：全盘只出 1 行均值时不写 `GROUP BY` |
| `BETWEEN '23:00' AND '00:00'` 查出 0 行 / `submit_time - start_time` 跨小时算错 | 左端点大于右端点恒假；MySQL 直减时间戳按十进制整数假减（非 60 进制） | 区间重叠正面写 `out_time >= 起点 AND in_time <= '24:00:00'`；时间差必用 `TIMESTAMPDIFF(SECOND, 早, 晚)` |
| 先按商品 `COUNT(DISTINCT user_id)` 再外层 `SUM` 算客单价偏低 | 同一用户跨商品被重复计入分母，违反 UV 不可加性 | N:1 连维表后直接在目标粒度一次性 `COUNT(DISTINCT user_id)` |
| `TIMESTAMPDIFF(SECOND,...)/3600` 末位小数与预期差 `0.009` | 题干明确规定“先按分钟截断再转小时”，按秒算保留了零头秒 | 紧盯题干下划线截断单位：指定按分钟算时用 `TIMESTAMPDIFF(MINUTE, 早, 晚) / 60` |
| 链路日志求“下单最多商品”漏滤 `step` 且只按 `product_id` 排序 | 未滤目标事件 `step = 'order'` 把未下单日志混入；`ORDER BY` 漏主排序键 `cnt DESC` | 事件漏斗日志必先 `WHERE step = '目标事件'` + `COUNT(DISTINCT 订单号)`；Top-1 必显式写 `ORDER BY cnt DESC, id ASC LIMIT 1` |
| 渠道分布错删空值脏数据 / 题干口径含糊翻车 | 漏看括号「含脏数据」与底注（如仅 `select` 有支付方式、空串标 `'error'`），直接过滤致空表 | 题干含糊拿预期输出算术反推并通读底注；锁目标步骤后在 CTE 用 `CASE WHEN col='' OR col IS NULL THEN 'error' ELSE col END` 打标再外层 `GROUP BY` |

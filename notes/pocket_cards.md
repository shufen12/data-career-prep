# 2.0 高频口袋卡（严格 ≤ 120 行｜仅留必背骨架与面试杀手锏）

> 说明：`notes/cheatsheet.md`（857 行）已冻结为只读词典；日常红区盲写与面试口述只翻本卡。

## 1. 标准 SQL 逻辑执行顺序 & 五步搭乐高法
- **执行顺序**：`FROM / JOIN` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT / OVER()` → `DISTINCT` → `ORDER BY` → `LIMIT`
- **五步搭乐高法**：① 先定粒度（结果每行代表什么）→ ② 内层 CTE 先去重/过滤候选池 → ③ 关联维表（多表先去重防膨胀）→ ④ 聚合或开窗 → ⑤ 外层筛选/排序/算占比

## 2. 6 大高频 SQL 面试模板
```sql
-- ① 分组 Top-N（候选池条件与升序 IS NOT NULL 必须写在内层 WHERE）
WITH ranked AS (
  SELECT *, ROW_NUMBER() OVER(PARTITION BY grp ORDER BY val DESC) AS rn
  FROM tbl WHERE val IS NOT NULL
)
SELECT * FROM ranked WHERE rn <= 3;

-- ② 同组前后行对比（连续/骤降/时间间隔）
SELECT id, ts, speed, speed - LAG(speed) OVER(PARTITION BY id ORDER BY ts) AS diff FROM frames;

-- ③ 条件计数 & 条件均值（严禁写 ELSE 0，NULL 自动跳过 AVG 分母）
SELECT grp,
  SUM(CASE WHEN flag = 1 THEN 1 ELSE 0 END) AS hit_cnt,
  ROUND(1.0 * SUM(CASE WHEN flag = 1 THEN 1 ELSE 0 END) / COUNT(*), 4) AS hit_rate,
  ROUND(AVG(CASE WHEN is_lux = 1 THEN price END), 0) AS lux_avg
FROM tbl GROUP BY grp;

-- ④ 先聚合再开窗算全局/帕累托累计占比（1.0 * 必须放最前）
WITH g AS (SELECT brand, COUNT(*) AS cnt FROM tbl GROUP BY brand)
SELECT brand, cnt,
  ROUND(1.0 * cnt / SUM(cnt) OVER(), 4) AS share,
  ROUND(1.0 * SUM(cnt) OVER(ORDER BY cnt DESC ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) / SUM(cnt) OVER(), 4) AS cum_share
FROM g ORDER BY cnt DESC;

-- ⑤ 反连接找缺失（严禁用 NOT IN 防 NULL 全灭，一律用 NOT EXISTS）
SELECT a.* FROM car_cfg a
WHERE NOT EXISTS (SELECT 1 FROM maint m WHERE m.car_id = a.car_id);

-- ⑥ 脏维表先去重再 LEFT JOIN（防主表行数暴涨）
WITH cfg AS (
  SELECT car_id, hw_ver FROM (
    SELECT *, ROW_NUMBER() OVER(PARTITION BY car_id ORDER BY updated_at DESC) AS rn FROM raw_cfg
  ) t WHERE rn = 1
)
SELECT f.*, c.hw_ver FROM frames f LEFT JOIN cfg c ON f.car_id = c.car_id;
```

### 三大排名窗口函数速辨（以 `100, 100, 90, 80` 降序为例）
| 函数 | 输出序号 | 核心特点 | 适用场景 / 避坑边界 |
|---|---|---|---|
| `ROW_NUMBER()` | `1, 2, 3, 4` | 不并列、连续 | **强去重**（`rn = 1`）、分页、严格取前 N 行；同值顺序不定需补第二排序键，**禁用于含并列的第 N 高值** |
| `RANK()` | `1, 1, 3, 4` | 并列、**跳号** | 体育竞赛式占位排名（前面有几人严格排在我前面）；**注意 `rk = 2` 遇并列第 1 会查空** |
| `DENSE_RANK()` | `1, 1, 2, 3` | 并列、**不跳号** | **求第 N 高/第 N 晚的数值或日期对应全部记录**（如第 2 高薪水、倒数第 3 入职日期的所有员工） |

- **`PARTITION BY` 铁律**：全表统一排名**不写** `PARTITION BY`；仅“按类别各自内部排名”时写类别列，严禁放唯一主键（每组仅 1 行，排名恒为 1）。

## 3. 当前 5 条结构级致命坑（提交前 5 秒自检）
1. **`GROUP BY` 分组列漏进 `SELECT`**：中间 CTE 用 `GROUP BY a, b` 后，`SELECT` 必须带上 `a, b`，否则外层丢维度。
2. **Top-N 候选池条件放错外层**：筛选条件（如车速 > 均速）及升序 `ROW_NUMBER` 的 `IS NOT NULL` **必须放内层 `WHERE`**，否则低速/空值抢占名次。
3. **`NOT IN` 遇 `NULL` 全灭 0 行**：子查询只要含 1 个 `NULL`，`NOT IN` 整句返回空；一律改 `NOT EXISTS`（或显式去空）。
4. **条件均值加 `ELSE 0` & 不核表写结论**：`AVG(CASE WHEN ... END)` 不写 `ELSE 0`；交付前对照结果表核对 5 秒（防看串行），结论必须给精确区间/权重占比且不脑补表外利润。
5. **多表/CTE 粒度与 `LEFT JOIN` 补零边界**：事实配多维表平铺直连；不同口径各自查原表再 `JOIN`；`LEFT JOIN` 产生的 `NULL` 须在外层 `COALESCE(..., 0)`（计数/占比补 0，均价禁补 0）。

## 4. 清洗核心防线 & 面试口述核心口径
- **清洗铁序**：先统一格式（`.str.strip().str.upper()`）再按时间升序 `sort_values` + `drop_duplicates(..., keep='last')`；先剔异常再算均值填充。
- **空值口径**：主键/金额等禁空列 `assert df[col].notna().all()`；合法空值列（如 `min_ttc` 无近距前车）才带 `isna() | (...)` 通行证；分组滑窗必先 `groupby('car_id')` 防跨车串行。
- **分析亮点口径（辛普森悖论）**：整体均值倒挂时，必须按关键混杂因子（如豪车占比 `30.98% vs 14.25%`）分层拆解，证伪“车越老越贵”错觉。
- **Data + AI 防幻觉架构**：**确定性 SQL / Python 算准全部数字** → 结构化 JSON 喂给 LLM 仅做异常归因与文案解读；公网展示带静态 JSON 缓存降级。

## 5. 业务级结论 10 秒速成流（扫表 3 眼 → 落笔 3 句 → 自检 4 关）
- **先扫 3 眼找重点（绝不逐行念表）**：
  1. **扫份额/集中度**：谁占大头？靠单一爆款还是多点矩阵？（盯 `share` / `cum_share`）
  2. **扫异常/价量错位**：谁反直觉？谁量价双高，谁是小样本假极值？（盯溢价倍数 + `cnt` 基数）
  3. **扫回业务目标**：结果怎么直接分层落地？（如切出「引流基本盘 / 利润重点 / 剔除长尾」）
- **再套 3 句固定骨架**：
  1. **【事实+反直觉】**：精确数字 + 对比倍数/百分点 + 样本量（小样本必标），禁用“差不多/将近/很多”。
  2. **【克制归因+边界】**：严守**相关 ≠ 因果**；只给可能原因 + 点出混杂因子（品牌/车龄/样本量）及**下一步拆表验证口径**。
  3. **【可执行动作】**：写死**具体对象（渠道/车型/分层）+ 具体动作 + 为什么 ROI 高**，禁用“加强运营”式空话。
- **交卷前 4 关秒检**：无模糊词｜极值带样本量｜分清事实与假设｜建议落到具体对象。

## 6. SQL 审题防翻车与高频选型补丁（10 倍提效速查）
- **首尾差 ≠ 相邻差（防 `LAG` 误用 + 列等列动态匹配）**：
  - 求「入职至今 / 首尾总变化」**严禁**用 `LAG()`（`LAG` 只算相邻单步差），应拆成 2 份独立 CTE（初始态 + 当前态）按主键 `JOIN` 横向相减（未变动者自动得 `0`）。
  - 每人日期不同时无需写死常量，联表后直接**列等列**匹配（如 `sa.from_date = em.hire_date`）；若存在首条记录晚于入职日的脏数据，兜底按 `from_date` 升序 `ROW_NUMBER() = 1`。
- **自连接 5 大场景 vs 窗口函数选型红线**：
  - **适用/必用自连接**：① 上下级指向（`e.mgr_id = m.emp_id`）；② 精准日历跨度留存（`DATEDIFF(b.dt, a.dt) = 1`，比 `LAG` 防断档）；③ MySQL 同表删重（`DELETE t1 FROM t t1 JOIN t t2 ON t1.k = t2.k AND t1.id > t2.id`）；④ 同组两两组合（`a.item < b.item` 防镜像）；⑤ 时间区间重叠（`a.start < b.end AND a.end > b.start`）。
  - **优先窗口函数**：Top-N 排名、累计汇总、相邻行对比（自连接不等值易 $O(N^2)$ 膨胀）。
- **`DELETE` 黑名单思维 & MySQL 两大引擎铁律**：
  - `SELECT` 匹配 = 留下展示；**`DELETE` 匹配 = 拉进黑名单删除**，未命中行原封不动留在原表（`DELETE t1` 只删左表行指针，不动 `t2`）。
  - **MySQL 同表删改禁令**：`DELETE/UPDATE` 子查询禁止直接扫描正在修改的同一张表，须改**自连接删除**或**外包一层临时表 `FROM (...) AS tmp`**。
  - **CTE 无效排序**：中间 CTE/子查询里**不带 `LIMIT` 的 `ORDER BY` 毫无意义**（被优化器丢弃或白耗排序），`ORDER BY` 只放最外层、`LIMIT` 前或 `OVER()` 内。
- **跨库拼接速查**：MySQL 优先 `CONCAT_WS(' ', a, b)`（自动跳 `NULL`，`CONCAT` 遇 `NULL` 全灭，MySQL 默认 `||` 是 `OR`）；SQLite 无 `CONCAT`，用 `a || ' ' || b`。
- **多值字符串“包含”匹配**：逗号拼接列找“包含某项”禁写 `=`，通用用 `LIKE '%目标%'`；若需防 `course30` 前缀误伤，MySQL 无空格逗号串改用 `FIND_IN_SET('目标', col) > 0`（有空格先 `REPLACE` 去空格）。
- **刷题 ROI 滤镜**：数分/智驾岗 90%+ 考复杂 `SELECT`；纯建表/索引/视图/外键 DDL 题扫过即跳，主攻**牛客《SQL 大厂面试真题》+ 力扣中国站 `SQL 50`**。
- **`JOIN` vs `LEFT JOIN` & 窗口分母口径**：保全集/查缺口留 0 行用 `LEFT JOIN`（全集放左，右表先聚成 1:1 防 `COUNT(*)` 数出 1），只看交集用 `JOIN`；`LEFT JOIN` 若把右表条件误写进 `WHERE` 会退化为 `INNER JOIN`；窗口占比写在内层 CTE（连接前）算“全平台份额”，写在外层算“子集内部占比”。
- **环比、首行基准与日期抽数**：相邻环比用 `LAG(col) OVER(PARTITION BY grp ORDER BY t)`；组内广播首行基准用 `FIRST_VALUE(col) OVER(PARTITION BY grp ORDER BY t)`（禁单行 `CASE WHEN` 当分母）；分组 Top-N 必查 4 要素（`PARTITION BY` / 主降序 / 同分次排序键 / 外层 `ORDER BY`）；MySQL 抽整数年月用 `YEAR(dt)` / `MONTH(dt)`，要 `'YYYY-MM'` 用 `DATE_FORMAT(dt, '%Y-%m')`。
- **连续登录/断签分桶母题（Gaps & Islands）**：先 `SELECT DISTINCT uid, dt` 人天去重（区间 `BETWEEN` 锁年份）→ 开窗算虚拟起点 `DATE_SUB(dt, INTERVAL ROW_NUMBER() OVER(PARTITION BY uid ORDER BY dt) DAY) AS grp`（开窗明细层禁加 `GROUP BY`）→ 按 `(uid, grp)` 聚 `COUNT(*)` 得各段天数 → 最外层按 `uid` 取 `MAX`。
- **聚合与 `CASE WHEN` 嵌套顺序 & 环比公式**：**先分组求均值再打标**用 `CASE WHEN AVG(col) >= 阈值`；**先逐行筛选再求均值**用 `AVG(CASE WHEN 条件 THEN col END)`（禁 `ELSE 0`）；环比永远是 `(本期 - 上期) / 上期`（分子必加括号，分母为上期基期）。
- **百分数排序 & MySQL 严格模式防坑**：`CONCAT(ROUND(100.0 * a / b, 1), '%')` 拼完变字符串，**`ORDER BY` 必按原始数值表达式排**（防 `'66.7%' > '100.0%'`）；`ONLY_FULL_GROUP_BY` 下 `GROUP BY` 须与 `SELECT` 表达式一致；`DISTINCT` 紧跟 `SELECT` 只写一次对多列组合去重；`INNER JOIN` 只滤连接键未匹配行，不滤非连接列 `NULL`。
- **MySQL 时间/日期计算面试全集（严禁直接 `dt2 - dt1`）**：
  - **满整周期差（截断小数）**：`TIMESTAMPDIFF(YEAR|MONTH|DAY|HOUR|MINUTE|SECOND, 早, 晚)`（**顺着写 `(早, 晚)`**；`YEAR` 算实岁/满周年，`HOUR` 会砍掉分钟小数）。
  - **小数精确时长**：先算小单位再除，如 `TIMESTAMPDIFF(SECOND, 早, 晚) / 3600`（小时）或 `/ 60`（分钟）或 `/ 86400`（精确天）。
  - **自然日/自然年/自然月差（不管时分秒与满不满整周期）**：自然天用 `DATEDIFF(晚, 早)`（**倒着写 `(晚, 早)`**，留存/连续首选）；自然年用 `YEAR(晚) - YEAR(早)`；自然月用 `(YEAR(晚)-YEAR(早))*12 + (MONTH(晚)-MONTH(早))` 或 `PERIOD_DIFF(DATE_FORMAT(晚,'%Y%m'), DATE_FORMAT(早,'%Y%m'))`（**禁直接 `MONTH(晚)-MONTH(早)`，跨年必出负数**）。
  - **日期加减 & 提取/过滤**：推算前后 N 天/月用 `DATE_ADD/DATE_SUB(dt, INTERVAL n DAY|MONTH|YEAR)`；抽整数用 `YEAR/MONTH/DAY/DATE(dt)`，按月分组用 `DATE_FORMAT(dt, '%Y-%m')`（4 位年必大写 `%Y`）；`DATETIME` 锁整年/整月用左闭右开 `>= '2024-01-01' AND < '2025-01-01'`（防 `BETWEEN '2024-12-31'` 漏掉最后一天非零点数据）。

## 7. 业务思维 4 问 & 10 个分析师专业词（写结论防空白）
- **① 量×价切四象限**：量大质高（核心支柱，倾斜资源）｜量大质低（走量基本盘，控成本）｜量小质高（稀缺高潜，先验样本量再扩供给）｜量小质低（长尾拖累，收缩剔除）。
- **② 见反直觉查两步**：先查**极值/小样本噪音**（基数效应），再查**结构性混杂 / 辛普森悖论**（拆层重算，如豪车 vs 普通车）。
- **③ 老板 4 本账出建议**：**开源**（补供给缺口）｜**止损**（纠错估价/口径）｜**提效**（资源向高 ROI 分层倾斜）｜**守边界**（缺周转/毛利等表外字段直接明说待补，禁拍脑袋）。
- **④ 10 个高频专业表达替换**：
  - 占比差值 → **上升/下降 X 个百分点**（严禁与相对增幅 `%` 混用）
  - 均值被高价组拉偏 → **结构性混杂（辛普森悖论）扭曲大盘均值**
  - 样本少不准 → **小样本偏差 / 基数效应**（`n=X`，统计稳定性不足）
  - 卖得多 vs 卖得贵 → **量价拆解**（规模贡献 vs 均价溢价）
  - 剩下的 vs 跌掉的 → **残值率（留存率）** vs **累计折旧率（流失率）**（二者互补和为 100%，严禁算反）
  - 拆开算 / 头部占大头 → **分层口径（分群评估）** / **头部集中度（帕累托效应）**
  - 好不好卖 / 赚不赚钱 → **库存周转率 & 资金占用周期** / **单车毛利 & ROI**（表外待补指标）
  - 别轻下因果结论 → **相关不等于因果**，需控变量（车型/公里数等）交叉验证

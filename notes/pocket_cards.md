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

## 3. 当前 4 条结构级致命坑（提交前 5 秒自检）
1. **`GROUP BY` 分组列漏进 `SELECT`**：中间 CTE 用 `GROUP BY a, b` 后，`SELECT` 必须带上 `a, b`，否则外层丢维度。
2. **Top-N 候选池条件放错外层**：筛选条件（如车速 > 均速）及升序 `ROW_NUMBER` 的 `IS NOT NULL` **必须放内层 `WHERE`**，否则低速/空值抢占名次。
3. **`NOT IN` 遇 `NULL` 全灭 0 行**：子查询只要含 1 个 `NULL`，`NOT IN` 整句返回空；一律改 `NOT EXISTS`（或显式去空）。
4. **条件均值加 `ELSE 0` & 不核表写结论**：`AVG(CASE WHEN ... END)` 不写 `ELSE 0`；交付前对照结果表核对 5 秒，结论必须给精确区间/权重占比。

## 4. 清洗核心防线 & 面试口述核心口径
- **清洗铁序**：先统一格式（`.str.strip().str.upper()`）再按时间升序 `sort_values` + `drop_duplicates(..., keep='last')`；先剔异常再算均值填充。
- **空值口径**：主键/金额等禁空列 `assert df[col].notna().all()`；合法空值列（如 `min_ttc` 无近距前车）才带 `isna() | (...)` 通行证；分组滑窗必先 `groupby('car_id')` 防跨车串行。
- **分析亮点口径（辛普森悖论）**：整体均值倒挂时，必须按关键混杂因子（如豪车占比 `30.98% vs 14.25%`）分层拆解，证伪“车越老越贵”错觉。
- **Data + AI 防幻觉架构**：**确定性 SQL / Python 算准全部数字** → 结构化 JSON 喂给 LLM 仅做异常归因与文案解读；公网展示带静态 JSON 缓存降级。

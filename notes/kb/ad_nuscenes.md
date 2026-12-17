# 智驾数据评测与 nuScenes / Data+AI 架构速查

> **返回总导航**：[_index.md](./_index.md)
> **定位**：服务 2027 春招王牌主项目（M8–M12：`nuScenes` 智驾数据挖掘 + Streamlit 回放 + LLM 异常诊断）与车企智驾数据评测岗面试深挖。

## 三分钟考前速览

> **本表秒跳**：[智驾指标口径](#核心指标口径与警戒线) ｜ [min-ttc合法空值](#min-ttc合法空值避坑) ｜ [Data+AI防幻觉](#确定性计算与llm解耦) ｜ [nuScenes五表](#nuscenes五表与corner-case挖掘) ｜ [Streamlit回放](#streamlit交互与真图回放)

- **智驾安全指标方向一眼辨**：
  - **接管率 / AEB 触发率**：**越小越好**（理想为 0）；
  - **MPI（平均接管里程）/ `min_ttc`（最小碰撞时间）**：**越大越安全**（`min_ttc < 1.2s` 危险，`< 0.6s` 极高危）。
- **Data + AI 防幻觉铁律**：**确定性 SQL / Python 先算准 100% 数字 → 封装结构化 JSON → 喂给 LLM 仅做异常归因与文案解读**；公网展示带静态 JSON 缓存降级，严禁把任何 API Key 提交进仓库。
- **工程避坑前置**：`nuScenes v1.0-mini` 必须解压至**纯英文路径**；`min_ttc` 在无近距前车时为**合法空值**，清洗禁一刀切删空或填 0。

---

## 智驾评测高频业务指标

### 核心指标口径与警戒线
| 指标 / 字段 | 业务白话含义 | 优化方向 | 实战警戒线与分析避坑 |
|---|---|---|---|
| **接管 (`takeover`) & 接管率** | 智驾系统搞不定或逼近险情，人类安全员抢方向盘/踩刹车接手 | **越小越好（理想 0）** | 绝不只报绝对次数，必算**接管率 = 接管次数 ÷ 样本/行程数**（如 5 趟接管 5 次 = 100% 不可用） |
| **MPI（Miles/km Per Intervention）** | 平均每发生一次接管前，自动驾驶能安全跑多少公里 | **越大越好** | 接管率的里程视角；须核对总里程分母是否混入人工驾驶段 |
| **TTC (`min_ttc`)** | *Time To Collision*：保持当前速度不刹车还有几秒撞上 | **越大越安全** | `> 2.5s` 较从容；`< 1.2s` 危险；**`< 0.6s` 极高危贴脸险情**；无前车时 `NaN` 为合法空值（**严禁填 0**） |
| **AEB (`is_aeb`)** | 自动紧急刹车（系统快撞时替人狠踩死刹车） | **越少越好** | 触发即意味着已贴碰撞边缘，既伤舒适性又暴露规划/感知短板 |
| **场景交叉切片** | 天气 × 车速段 × 时段 × 道路类型交叉组合 | 定位最差 Top 1–2 切片 | 盯**高接管率 + 低 `min_ttc`** 组合，作为 Corner Case 优先排查目标 |

- 🔗 **跨表直跳**：SQL 急减速检测见 [相邻单步差与环比-LAG](./sql.md#相邻单步差与环比-lag)｜Pandas 多车滑窗见 [多车分车滑窗-rolling](./pandas_python.md#多车分车滑窗-rolling)｜切片业务结论写法见 [交卷四关秒检与五秒核表](./business_metrics.md#交卷四关秒检与五秒核表)。

### min-ttc合法空值避坑
- ❌ **典型踩坑**：用 `df['min_ttc'].fillna(0)` 填补空值 → 把“前方空旷无车”算成“0 秒即刻碰撞”，整份评测报告彻底失真；
- ✅ **正确做法**：清洗时带合法空值通行证 `df['min_ttc'].isna() | (df['min_ttc'] >= 0)`，算均值时自然跳过 `NaN`。
- 🔗 **跨表直跳**：Pandas 通行证代码模板见 [合法空值通行证与先删后填](./pandas_python.md#合法空值通行证与先删后填)｜SQL 空值陷阱见 [NOT-IN遇NULL全灭与NOT-EXISTS](./sql.md#not-in遇null全灭与not-exists)。

---

## Data-AI防幻觉架构

### 确定性计算与LLM解耦
```text
[SQLite 3表 / Pandas 确定性计算]
        ↓ 产出 100% 精确数字 + 规则命中的异常片段
[结构化 JSON 诊断包]  ──(公网无 Key / 超时降级)──→  [预计算静态 JSON 缓存]
        ↓ 喂给 LLM（严禁 LLM 自行做算术）
[自然语言异常归因 & 排查建议]
```
- **面试必答追问（“怎么防止大模型胡编数据？”）**：
  1. **计算与解读彻底解耦**：所有 KPI、均值、占比、Corner Case 帧列表全部由确定性 SQL/Python 算死并过 `assert`，LLM 的输入上下文只有结构化 JSON，不接触原始大表、不做算数；
  2. **Prompt 约束与来源锚定**：要求 LLM 每条归因必须引用 JSON 中已有的具体 `scene_token` 与精确数值，禁止推断表外信息；
  3. **工程韧性与安全**：公网展示提供预计算静态 JSON 缓存兜底（防 API 限流/断网演示翻车）；API Key 仅走环境变量/本地 `.env`（进 `.gitignore`），绝不硬编码提交 GitHub。
- 🔗 **跨表直跳**：SQLite 建库模板见 [Python-sqlite3持久化建库](./pandas_python.md#python-sqlite3持久化建库)｜出厂 `assert` 强校验见 [assert出厂安检门](./pandas_python.md#assert出厂安检门)｜CTE 确定性查询见 [CTE语法铁律-WITH](./sql.md#cte语法铁律-with)。

---

## nuScenes五表与Corner-Case挖掘

- *(规划于 `12/23–01/04` M8–M10 阶段由 AI 小打卡按统一模板增量沉淀：)*
  - **M8**：`nuscenes-devkit` + `v1.0-mini` 纯英文路径解压、`scene → sample → sample_data / ego_pose / sample_annotation` 指针链与 5 表导出；
  - **M9**：自车速度/加速度计算、周边目标与遮挡等级统计、丢帧/时间戳跳变质检；
  - **M10**：Corner Case 规则挖掘阈值设计、SQLite 3 表（`scenes`/`frame_metrics`/`mined_cases`）建模与 5 条高频排查 SQL。
- 🔗 **跨表直跳**：多表关联防暴涨见 [脏维表先去重防行数暴涨](./sql.md#脏维表先去重防行数暴涨) 与 [宽长表变形与多表合并-concat-merge](./pandas_python.md#宽长表变形与多表合并-concat-merge)。

---

## Streamlit交互与真图回放

- *(规划于 `01/05–01/17` M11–M12 阶段增量沉淀：Streamlit 3 板块布局、`render_sample_data` 真图回放缓存、自然语言问数护栏与公网部署 checklist)*

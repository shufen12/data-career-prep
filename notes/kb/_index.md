# 求职实战分域速查库（`notes/kb/` 总导航）

> **定位**：2027 届数据 / 智驾数据岗求职实战**温层速查库**（按需查阅与增量沉淀；日常开局 AI 不全量读取，防上下文膨胀）。
> **热层强提取入口**：进度与 ≤5 条结构级致命坑见 [AI学习进度与跨会话交接.md](../../AI学习进度与跨会话交接.md)；零剧透间隔盲写调度见 [mistake_log.md](../mistake_log.md)。
> **个人知识库边界**：本目录专攻**求职实战与项目速查**；长期通用底层概念沉淀在个人主 `Obsidian Vault/02_知识库/`，两库严格隔离、绝不双写（必要处仅挂单向指针）。

---

## 五大分域速查表总览

| 分域表 | 核心职责与覆盖范围 | 适用阶段 | 链接 |
|---|---|---|---|
| **SQL 实战速查** | 执行顺序、5 步搭乐高、聚合/`CASE WHEN`、`JOIN`/自连接、`NOT EXISTS`/CTE、窗口母题（Top-N/Gaps&Islands/环比）、MySQL 时间字符串与 10 条排雷 | 全程贯穿（OJ 110–120 题 + M7 + M10） | [sql.md](./sql.md) |
| **Pandas & Python 速查** | 数据分析 6 步 SOP、Pandas 读写/清洗/质检/分箱/滑窗/合并、`sqlite3` 建库、脱水精炼版 Matplotlib、Python/Linux/Git 极简备查 | M1–M6 + M8–M10 清洗特征 | [pandas_python.md](./pandas_python.md) |
| **Power BI & Excel 速查** | Power Query 验型、DAX 新建列 vs 度量值、6 大基础 DAX 积木、`DIVIDE`/`CALCULATE`/`ALLEXCEPT`、交互筛选机制、后期 Excel | M7（Power BI）+ M12.5（Excel） | [bi_excel.md](./bi_excel.md) |
| **业务分析与指标体系** | 生产级 3 句结论闭环、辛普森悖论与截断偏差防雷、口径红线、异动排查「先数后业」、量价四象限与 10 词、六维分析思维映射、后期留存/漏斗/AB | M7–M12.5 + 面试深挖 | [business_metrics.md](./business_metrics.md) |
| **智驾业务与项目架构** | 智驾评测指标（接管率/MPI/TTC/AEB）、Data+AI 防幻觉架构、nuScenes 5 表与 Corner Case 挖掘、Streamlit 回放部署 | M8–M12 王牌主项目 | [ad_nuscenes.md](./ad_nuscenes.md) |

> **冷归档**：旧版 857 行单文件速查字典已完整封存至 [archive/cheatsheet_v1_legacy.md](../archive/cheatsheet_v1_legacy.md)（只读兜底，不再更新）。

---

## 跨工具核心概念点对点直跳矩阵

点击任意格子，**一步直跳目标表对应知识点**（在 Obsidian 里按住 `Ctrl` 悬停可直接弹窗预看该小节）：

| 分析意图 / 核心问题 | SQL 视角 | Pandas 视角 | Power BI / DAX 视角 | 业务与项目视角 |
|---|---|---|---|---|
| **分组汇总回贴原表**（不压扁行数） | [窗口函数回贴](./sql.md#窗口函数与高频母题) / [聚合与CASE嵌套](./sql.md#聚合与case-when嵌套方向) | [groupby.transform 回贴](./pandas_python.md#分组均值回贴原表-transform) | [CALCULATE + ALLEXCEPT](./bi_excel.md#动态品牌分层-calculate-allexcept) | [禁拿因变量切分组防截断偏差](./business_metrics.md#禁拿因变量切分组防截断偏差) |
| **多表横向拼宽 + 防行数暴涨** | [脏维表去重再LEFT JOIN](./sql.md#脏维表先去重防行数暴涨) | [pd.merge + assert验行](./pandas_python.md#宽长表变形与多表合并-concat-merge) | [Power Query 接入验型](./bi_excel.md#power-query接入与验型) | [nuScenes 5表关联](./ad_nuscenes.md#nuscenes五表与corner-case挖掘) |
| **条件计数 / 离散分箱打标** | [条件计数与CASE WHEN](./sql.md#条件计数与条件均值-case-when) | [pd.cut 分箱](./pandas_python.md#分箱cut与时间dt处理) / [groupby.agg](./pandas_python.md#多指标命名聚合-groupby-agg) | [SWITCH 多分支新建列](./bi_excel.md#switch多分支新建列) / [6大DAX积木](./bi_excel.md#面试必背六大基础dax积木) | [量价四象限与专业词典](./business_metrics.md#量价四象限与老板四本账) |
| **空值、除零与条件均值边界** | [NOT EXISTS防全灭](./sql.md#not-in遇null全灭与not-exists) / [外层补零禁均价补零](./sql.md#left-join外层补零与均价禁补零) | [合法空值通行证](./pandas_python.md#合法空值通行证与先删后填) | [DIVIDE防除零与ALL](./bi_excel.md#divide防除零与all全盘分母) / [比率禁建列案例](./bi_excel.md#比率禁建列真翻车案例) | [min_ttc合法空值避坑](./ad_nuscenes.md#min-ttc合法空值避坑) / [4大口径防雷](./business_metrics.md#四大高频口径计算防雷) |
| **全局份额 / 累计占比与基准值** | [先聚合再开窗占比](./sql.md#先聚合再开窗算全局与累计占比) / [FIRST_VALUE首行基准](./sql.md#首行基准广播-first-value) | [多指标命名聚合](./pandas_python.md#多指标命名聚合-groupby-agg) | [ALL全盘份额分母](./bi_excel.md#divide防除零与all全盘分母) | [扫份额集中度](./business_metrics.md#先扫三眼找重点) / [残值率与折旧率](./business_metrics.md#百分点与百分比及残值率折旧率) |
| **同组前后行对比 & 滑动窗口** | [LAG相邻差与环比](./sql.md#相邻单步差与环比-lag) / [连续断签分桶](./sql.md#连续断签分桶-gaps-and-islands) | [多车分车滑窗rolling](./pandas_python.md#多车分车滑窗-rolling) | [筛选上下文三步引擎](./bi_excel.md#筛选上下文三步引擎) | [智驾急减速与高危指标](./ad_nuscenes.md#核心指标口径与警戒线) |
| **去重保最新 & 分组 Top-N** | [分组TopN四要素](./sql.md#分组topn) | [去重保最新与安全转类型](./pandas_python.md#去重保最新与安全转类型) | [新建列vs度量值](./bi_excel.md#新建列与新建度量值) | [异动Top20异常排查](./business_metrics.md#异动排查三步法先数后业) |
| **反直觉拆层与异动归因** | [聚合与CASE嵌套拆层](./sql.md#聚合与case-when嵌套方向) / [环比括号红线](./sql.md#环比公式与括号红线) | [assert出厂安检熔断](./pandas_python.md#assert出厂安检门) | [看板交叉筛选破案](./bi_excel.md#看板交互与口径对齐) | [辛普森悖论](./business_metrics.md#辛普森悖论与结构性混杂) / [先数后业排查](./business_metrics.md#异动排查三步法先数后业) |
| **确定性落库与防幻觉闭环** | [CTE确定性查询](./sql.md#cte语法铁律-with) | [sqlite3持久化建库](./pandas_python.md#python-sqlite3持久化建库) | [看板对齐底层SQL](./bi_excel.md#看板交互与口径对齐) | [Data+AI确定性解耦](./ad_nuscenes.md#确定性计算与llm解耦) / [3句业务结论](./business_metrics.md#落笔三句骨架与正反例) |
| **端到端分析思维与方法论** | [CTE确定性查询](./sql.md#cte语法铁律-with) | [assert出厂安检熔断](./pandas_python.md#assert出厂安检门) | [看板交叉筛选破案](./bi_excel.md#看板交互与口径对齐) | [六维能力与毛选映射](./business_metrics.md#分析师六维能力与毛选思维映射) / [三证复核SOP](./ad_nuscenes.md#急刹单帧质疑三证据复核sop) |

---

## 写入标准与点对点防断锚规矩

1. **单表双层结构**：
   - **表头（~20–30 行）**：`三分钟考前速览`（本表秒跳导航 + 核心心智模型 + Top 红线），确保面试/红区盲写前 3 分钟可扫完核心。
   - **正文（不设硬行数上限）**：每条高价值模块写清 **① 底层逻辑 → ② 最小可运行骨架 → ③ `❌ 错法 vs ✅ 正解` 与适用边界 → ④ `🔗 跨表直跳`（双向点对点 `#锚点`）**。
2. **三端零冲突标题与 `#锚点` 硬规范（防止改号/跨端断链）**：
   - 全层级标题（`##` / `###` / `####`）**一律不加数字序号、空格、反引号或中英文标点**，仅用中文 + 英文关键词 + 短横线 `-` 拼接（如 `### 动态品牌分层-CALCULATE-ALLEXCEPT`）；
   - 跨表与表内链接统一用**标准相对路径 + 全小写 `#锚点`**（如 `[DAX 动态品牌分层](./bi_excel.md#动态品牌分层-calculate-allexcept)`），确保 **Obsidian（直跳 + `Ctrl` 悬停预览）、GitHub、VS Code 三端 100% 字节一致生效**；
   - 同一文件内禁止重名标题；新增或微调标题后须保持被指向锚点同步校验零断链。
3. **准入「三不收」红线**：
   - ❌ **不收纯鼠标 UI 点击流水账**（如 Power BI 哪个菜单调字号、哪颗按钮改颜色）；
   - ❌ **不收 IDE / AI 秒查的 API 全参数词典**（如 Matplotlib 几十个线型/色值参数清单）；
   - ❌ **不逐题贴单道 OJ 题解**（单题错因进 [mistake_log.md](../mistake_log.md) 做零剧透间隔盲写；只有**提炼成通用母题/复用模式**才写入 [sql.md](./sql.md)）。
4. **400 行软性整理提醒线 & AI 代笔协议**：
   - 单张域表超过 **400 行**时不卡写入、不压成难读短句，仅触发 AI 提醒做一次去重重排；
   - 日常「新课小打卡」与「总打卡」由 AI 按上述规范与锚点规则增量写入对应域表并补齐双向跨表直跳，学习者仅花 1 分钟扫阅验收。
5. **每日 5 分钟 2 题闪电战（防“只建不测”）**：
   - 每天总打卡之前（刷完 4 道大厂 SQL 后），由 AI 优先抽交接单到期的「闪电战待复抽」，余量从本库加权抽 **≥3 天未碰的老域 + 跨工具同构概念**（避开当日已考内容、禁考 IDE 细碎语法参数），纯文本闭卷快答 2 题（只考反例抓错 / 概念辨析 / 业务口径，每题 2–3 句）；
   - 答错当场给 1 句核心纠偏 + 甩该知识点精准 `#锚点` 链接供 30 秒回扫，并记入交接单仪表盘「闪电战待复抽」（`+3天` 到期优先重抽，上限 ≤3 条，一次答对即清；同根因连错 ≥2 次自动晋升交接单「≤5 条致命坑」）。

# 智驾数据评测与 nuScenes / Data+AI 架构速查

> **返回总导航**：[_index.md](./_index.md)
> **定位**：服务 2027 春招王牌主项目（M8–M12：`nuScenes` 智驾数据挖掘 + Streamlit 回放 + LLM 异常诊断）与车企智驾数据评测岗面试深挖。

## 三分钟考前速览

> **本表秒跳**：[智驾指标口径](#核心指标口径与警戒线) ｜ [min-ttc合法空值](#min-ttc合法空值避坑) ｜ [Data+AI防幻觉](#确定性计算与llm解耦) ｜ [nuScenes五表地图](#五表关系总地图与粒度) ｜ [表容器与全列注释](#常用表容器骨架与逐列中文注释) ｜ [传感器时间异步](#多传感器时间异步与lidar基准) ｜ [距与2Hz丢帧质检](#关键帧距与2hz丢帧质检口径) ｜ [运动学与急刹核验](#自车运动学特征与急刹三证核验) ｜ [高频sweeps与近似TTC](#高频sweeps轨迹与近似ttc口径边界) ｜ [自车系投影与降噪漏斗](#自车坐标系投影与三轮降噪漏斗) ｜ [M10规则挖掘与SQLite三表](#m10分角色规则挖掘与sqlite三表) ｜ [Streamlit回放](#streamlit交互与真图回放)

- **智驾安全指标方向一眼辨**：
  - **接管率 / AEB 触发率**：**越小越好**（理想为 0）；
  - **MPI（平均接管里程）/ `min_ttc`（最小碰撞时间）**：**越大越安全**（`min_ttc < 1.2s` 危险，`< 0.6s` 极高危）。
- **nuScenes 一句话降维**：就是 **5 张用 `token`（主键 ID）串起来的 SQL 表**；`nusc.get('表名', token)` = `SELECT * FROM 表名 WHERE token = '...'`；算自车速度统一从 **`LIDAR_TOP`** 拿 `ego_pose`，看路面照片从 **`CAM_FRONT`** 拿 `filename`。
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

### 五表关系总地图与粒度

把 `nuScenes v1.0-mini` 想象成：**一辆装了 12 个传感器的测试车，拍了 10 段 20 秒短视频，按 SQL 关系拆成 5 张主表 + 1 张辅助日志表。**

- **万能翻译器**：每行 32 位主键叫 **`token`**；拿整表用点号 **`nusc.scene`**；按钥匙查单行用 **`nusc.get('表名', 钥匙)`**（= SQL `WHERE token = ...`）。

```mermaid
flowchart TD
    BOX["大箱子 nusc = NuScenes(v1.0-mini)"] -->|"点名拿整表 nusc.scene"| SCENE
    SCENE["1. scene 短视频目录 · 10行"] -->|"scene.log_token (N:1)"| LOG["辅助. log 城市与日期 · 8行"]
    SCENE -->|"scene.first_sample_token (1:N 起点)"| SAMPLE["2. sample 2Hz关键帧 · 404行"]
    SAMPLE -->|"sample.next 火车链表 直到空串停"| SAMPLE
    SAMPLE -->|"sample.data.LIDAR_TOP (+0ms基准)"| SD_L["3a. sample_data 激光雷达 · 关键帧"]
    SAMPLE -->|"sample.data.CAM_FRONT (取照片filename)"| SD_C["3b. sample_data 前摄像头 · 关键帧"]
    SD_L -->|"sd.ego_pose_token (1:1 唯一桥梁)"| EGO["4. ego_pose 自车GPS坐标 x,y · 31,206行"]
    SAMPLE -->|"for 遍历 sample.anns 列表 (1:N)"| ANN["5. sample_annotation 障碍物框 · 18,538行"]
```

> **六表接力连接键一键速记（Python 精确写法）**：
> - `scene → log`：`scene['log_token']` ｜ `scene → sample`：`scene['first_sample_token']` 再一路 `sample['next']`
> - `sample → sample_data`：`sample['data']['LIDAR_TOP']`（算速度坐标） / `sample['data']['CAM_FRONT']`（拿路面照片 `filename`）
> - `sample_data → ego_pose`：`sd_lidar['ego_pose_token']` ｜ `sample → sample_annotation`：`for a in sample['anns']:`

### 常用表容器骨架与逐列中文注释

把 `nusc` 想成**俄罗斯套娃**，先记住 3 层容器铁律；下面按表分组，**每张表直接给出「铺成真实表格的 2 行原貌（token 首尾真实咬合！）」+「单行 Python 容器骨架与中文注释」**，不用来回翻页！

| 层级 | Python 容器类型 | 怎么取数据（唯一铁律） |
|---|---|---|
| **大箱子 `nusc`** | `NuScenes` 对象 | 拿**整表**用点号 `nusc.scene`；按钥匙查**单行**用 `nusc.get('表名', 钥匙)` |
| **整张表 `nusc.scene` 等** | **`list[dict]`**（列表套字典） | 用 `for scene in nusc.scene:` 逐行拎出单个字典 |
| **单条记录**（每张表 1 行） | **`dict`**（普通字典） | 用 `字典['列名']` 直接取值（**绝不再对它调 `nusc.get` 查字段！**） |

> *以下全部数据实测自 `C:\nuscenes_data`（`v1.0-mini`），token 截前 8 位展示以便肉眼核对主外键咬合；**★ 为高频必用列**。*

#### scene-短视频目录表
*(共 `10` 行｜`1行 = 1段约20秒短视频`｜整表：`nusc.scene`)*

| ★ `token`<br>场景主键 | ★ `name`<br>人类编号 | ★ `nbr_samples`<br>总关键帧数 | ★ `log_token`<br>外键→log | ★ `first_sample_token`<br>第1帧→sample | ★ `description`<br>人工路况简介 |
|---|---|---:|---|---|---|
| `cc8c0bf5` | `scene-0061` | 39 | `7e25a2c8` | `ca9a282c` | Parked truck, construction, turn left... |
| `fcbccedd` | `scene-0103` | 40 | `53cf9c55` | `3e8750f3` | Many peds right, wait for turning car... |

```python
# 单行容器：纯平面字典 dict（另含 last_sample_token 尾帧主键）
{
    "token":              "cc8c0bf5...", # ★ str  自己主键
    "name":               "scene-0061",  # ★ str  场景编号（分组/报告用）
    "description":        "Parked...",   # ★ str  路况简介（含夜间/施工标签）
    "nbr_samples":        39,            # ★ int  该场景总帧数（assert核对）
    "first_sample_token": "ca9a282c...", # ★ str  起点钥匙 → nusc.get('sample', ...)
    "last_sample_token":  "ed5fc18c...", #   str  尾帧主键
    "log_token":          "7e25a2c8...", # ★ str  外键 → nusc.get('log', ...)
}
```

#### log-采车城市与日期表
*(共 `8` 行｜`1行 = 1次测试车出车记录`｜查法：`nusc.get('log', scene['log_token'])`)*

| `token`<br>日志主键 | ★ `location`<br>城市街区 | ★ `date_captured`<br>采集日期 | `vehicle`<br>测试车号 |
|---|---|---|---|
| `7e25a2c8` | `singapore-onenorth` | `2018-07-24` | `n015` |
| `53cf9c55` | `boston-seaport` | `2018-08-01` | `n008` |

```python
# 单行容器：纯平面字典 dict（另含 logfile、map_token）
{
    "token":         "7e25a2c8...",       #   str  主键（被 scene['log_token'] 指向）
    "location":      "singapore-onenorth",# ★ str  城市街区（新加坡 vs 波士顿）
    "date_captured": "2018-07-24",        # ★ str  采集日期
    "vehicle":       "n015",              #   str  测试车编号
}
```

#### sample-关键帧快照表
*(共 `404` 行｜`1行 = 每0.5秒1个2Hz关键帧`｜查法：`nusc.get('sample', cur_token)`)*

| ★ `token`<br>本帧主键 | ★ `scene_token`<br>外键→scene | ★ `timestamp`<br>微秒时间μs | `prev`<br>上一帧 | ★ `next`<br>下一帧 | ★ `data`<br>12传感器字典 | ★ `anns`<br>障碍物ID列表 |
|---|---|---:|---|---|---|---|
| `ca9a282c` | `cc8c0bf5` | `1532402927647951` | `''` | `39586f9d` | `{LIDAR: 9d9bf11f, CAM: e3d495d4...}` | `[ef63a697, 6b89da9b...]` (69个) |
| `39586f9d` | `cc8c0bf5` | `1532402928147847` | `ca9a282c` | `356d81f3` | `{LIDAR: 4f792c8d, CAM: 4b6870ae...}` | `[...]` (78个) |

```python
# 单行容器：★ 字典套字典（data）+ 字典套列表（anns）！
{
    "token":       "ca9a282c...",    # ★ str  本帧主键
    "timestamp":   1532402927647951, # ★ int  微秒（/ 1e6 变秒，相邻差约0.5s）
    "scene_token": "cc8c0bf5...",    # ★ str  外键 → scene
    "prev":        "",               #   str  上一帧 ID（首帧为空串 ''）
    "next":        "39586f9d...",    # ★ str  下一帧 ID（尾帧为空串 ''）
    "data": {                        # ★ dict 字典套字典 → 两层方括号取值！
        "LIDAR_TOP": "9d9bf11f...",  #   sample['data']['LIDAR_TOP'] → sample_data
        "CAM_FRONT": "e3d495d4...",  #   sample['data']['CAM_FRONT'] → sample_data
    },
    "anns": [                        # ★ list[str] 字典套列表 → len()数框 / for遍历
        "ef63a697...", "6b89da9b...",
    ],
}
```

#### sample-data-传感器文件清单表
*(共 `31,206` 行｜`1行 = 1个传感器拍的1个文件，含关键帧 samples 与连拍 sweeps`｜查法：`nusc.get('sample_data', sample['data'][通道])`)*

| `token`<br>记录主键 | `sample_token`<br>外键→sample | ★ `channel`<br>传感器通道 | ★ `ego_pose_token`<br>外键→ego_pose | `is_key_frame`<br>是否关键帧 | `timestamp`<br>快门微秒时间 | ★ `filename`<br>照片/点云相对路径          |
| --------------- | --------------------------- | -------------------- | --------------------------------- | ----------------------- | --------------------: | ---------------------------------- |
| `9d9bf11f`      | `ca9a282c`                  | `LIDAR_TOP`          | `9d9bf11f`                        | `True`                  |    `1532402927647951` | `samples/LIDAR_TOP/...951.pcd.bin` |
| `e3d495d4`      | `ca9a282c`                  | `CAM_FRONT`          | `e3d495d4`                        | `True`                  |    `1532402927612460` | `samples/CAM_FRONT/...460.jpg`     |




```python
# 单行容器：纯平面字典 dict（另含 sensor_modality、height/width、calibrated_sensor_token）
{
    "token":          "e3d495d4...",         #   str  本条记录主键
    "sample_token":   "ca9a282c...",         #   str  外键 → sample
    "ego_pose_token": "e3d495d4...",         # ★ str  外键 → ego_pose（找自车坐标唯一桥梁）
    "filename":       "samples/CAM_FRONT/...jpg", # ★ str  图片/点云路径（网页回放靠它）
    "channel":        "CAM_FRONT",           # ★ str  12通道名（LIDAR_TOP / CAM_FRONT等）
    "is_key_frame":   True,                  #   bool True=关键帧，False=sweeps连拍帧
    "timestamp":      1532402927612460,      #   int  快门微秒时间（与sample差0~50ms）
}
```

#### ego-pose-自车定位坐标表
*(共 `31,206` 行｜`1行 = 1次传感器快门瞬间的自车GPS位置`｜查法：`nusc.get('ego_pose', sd_lidar['ego_pose_token'])`)*

| `token`<br>定位主键 | ★ `timestamp`<br>定位微秒时间 | ★ `translation`<br>自车地图坐标 `[x, y, z]`（米） | `rotation`<br>车头朝向四元数 |
|---|---:|---|---|
| `9d9bf11f` *(LIDAR_TOP)* | `1532402927647951` | `[411.30, 1180.89, 0.0]` | `[0.57, -0.002, 0.01, -0.82]` |
| `e3d495d4` *(CAM_FRONT)* | `1532402927612460` | `[411.42, 1181.20, 0.0]` *(早35ms差0.33米!)* | `[0.57, -0.002, 0.01, -0.82]` |

```python
# 单行容器：★ 字典套数字列表（translation 用 [0] 取 x、[1] 取 y）
{
    "token":       "9d9bf11f...",          #   str         主键
    "timestamp":   1532402927647951,       # ★ int         微秒（/ 1e6 变秒，算帧间 dt）
    "translation": [411.30, 1180.89, 0.0], # ★ list[float] [x, y, z] 米（相邻位移÷dt=车速）
    "rotation":    [0.57, -0.002, ...],    #   list[float] 四元数（本项目不用手推）
}
```

#### sample-annotation-周边障碍物标注表
*(共 `18,538` 行｜`1行 = 某关键帧周围的1个障碍物3D框`｜查法：`for a in sample['anns']: nusc.get('sample_annotation', a)`)*

| `token`<br>框主键 | `sample_token`<br>外键→sample | ★ `category_name`<br>障碍物分类 | ★ `visibility_token`<br>遮挡等级(字符串!) | ★ `translation`<br>中心坐标 `[x, y, z]`（米） | `size`<br>尺寸 `[宽,长,高]` | `num_lidar_pts`<br>激光点数 |
| -------------- | --------------------------- | -------------------------- | ---------------------------------- | -------------------------------------- | ---------------------- | ----------------------: |
| `ef63a697`     | `ca9a282c`                  | `human.pedestrian.adult`   | `'1'` *(重度遮挡)*                     | `[373.26, 1130.42, 0.8]`               | `[0.62, 0.67, 1.64]`   |                       1 |
| `6b89da9b`     | `ca9a282c`                  | `human.pedestrian.adult`   | `'2'` *(中度遮挡)*                     | `[378.89, 1153.35, 0.86]`              | `[0.78, 0.77, 1.71]`   |                       2 |


```python
# 单行容器：★ 字典套数字列表 + 字符串等级陷阱（另含 instance_token 跨帧追踪ID）
{
    "token":            "ef63a697...",            #   str  框主键
    "sample_token":     "ca9a282c...",            #   str  外键 → sample
    "instance_token":   "bc58c0...",              #   str  同一物体跨帧追踪 ID
    "category_name":    "human.pedestrian.adult", # ★ str  行人 .startswith('human.pedestrian')
    "visibility_token": "1",                      # ★ str（不是int！必加引号 == '1'）
                                                  #   '1'=0-40%重遮挡 | '2'=40-60% | '3'=60-80% | '4'=80-100%清晰
    "translation":      [373.26, 1130.42, 0.8],   # ★ list[float] 与自车同坐标系（勾股算距离）
    "size":             [0.62, 0.67, 1.64],       #   list[float] [宽, 长, 高] 米
    "num_lidar_pts":    1,                        #   int  激光点数（0多为远距/盲区）
}
```

- ❌ **今日实战 3 大高频剥皮翻车点**：
  1. 已经拿到单行字典 `ann` 后又对它调 `nusc.get(...)` 覆盖成整行字典 → **查整行才用 `nusc.get`，取列一律用 `字典['键名']`**；
  2. `visibility_token == 1` 漏单引号 → 字符串 `'1'` ≠ 整数 `1`，直接全判假变成 0；
  3. 计数归零 `count = 0` 写进内层 `for` 里 → 每圈被擦掉归零，归零永远放门外、`+= 1` 放门里。

### 多传感器时间异步与LIDAR基准

- **为什么同一帧（`sample`）里，前摄像头和激光雷达会差 10–50 毫秒？**
  1. **激光雷达是转圈扫的（20Hz，转 1 圈 50ms）**：系统等激光束转到正前方才触发前摄像头拍照、转到后面才触发后摄像头拍照，6 个相机天生错开 0–50ms；
  2. **传感器采样频率不同**：激光雷达 20Hz（50ms）、相机 12Hz（83ms）、毫米波雷达 13Hz（77ms），打包进同一 `sample` 时只能各取离定格瞬间最近的那一拍。
- **本机真库 `sample[0]` 实测偏差（相对 `sample['timestamp']`）**：
  - `LIDAR_TOP`：**`+0.00 ms`**（基准老大哥，与 `sample` 严丝合缝）
  - `CAM_FRONT`：`-35.49 ms` ｜ `CAM_FRONT_LEFT`：`-43.11 ms` ｜ `CAM_BACK`：`-10.43 ms` ｜ `RADAR_FRONT`：`+16.23 ms`
- **物理后果（面试高频追问）**：车速 72 km/h（20 m/s）时，40 毫秒车已冲出 **0.8 米**；若所有传感器共用一个粗略坐标会导致框图重影，所以 `ego_pose` 必须挂在每条 `sample_data` 下。
- ❌ **典型踩坑**：算自车速度时一会儿从 `CAM_FRONT` 拿 `ego_pose`、一会儿从 `LIDAR_TOP` 拿，或直接盲遍历整张 `sample_data` 表（把 3 万条无标注 `sweeps` 混进关键帧！）。
- ✅ **工程铁律**：
  1. **取自车坐标 & 时间戳（算速度/加速度）**：统一走 `sample['data']['LIDAR_TOP']` → `sample_data` → `ego_pose`；
  2. **取路面实景图（网页回放）**：统一走 `sample['data']['CAM_FRONT']` → `sample_data['filename']`；
  3. **保关键帧纯净**：永远从 `scene → sample → sample['data'][ch]` 往下查，天然 100% 是 `is_key_frame == True` 的 404 帧。

### 五表指针最小查询骨架

> 只记这 4 行底层查表积木，剩下的全部是你熟悉的 Python 循环 + Pandas 表格！

```python
# 1. 加载数据集（纯英文路径）
nusc = NuScenes(version="v1.0-mini", dataroot="C:/nuscenes_data", verbose=False)

# 2. 按主键查单条记录（等价于 SQL WHERE token = ...）
sample = nusc.get("sample", scene["first_sample_token"])

# 3. 顺着 next 链表走完整个场景（尾帧的 next 是空字符串 ''）
while cur_token != "":
    sample = nusc.get("sample", cur_token)
    # ... 查 LIDAR_TOP 的 sample_data -> ego_pose；查 CAM_FRONT 的 filename；遍历 sample["anns"]
    cur_token = sample["next"]
```

- ❌ **防错边界（尾帧吞噬惨案）**：
  - 永远写 **`while cur_token != "":`**（看当前帧 ID，处理完尾帧再更新成 `""` 退出）；
  - **千万别写成 `while sample["next"] != "":`**——走到最后 1 帧时 `next` 已经是 `""`，条件当场变假跳出循环，**尾帧根本进不去 `append`**，10 个场景直接丢 10 帧（404 变 394）！
  - **双道 `assert` 熔断**：单场景 `while` 外写 `assert frame_idx == scene["nbr_samples"]`，全局写 `assert len(df) == len(nusc.sample)`（20s 按 2Hz 含首尾植树 + 剪辑微浮动，每段 39–41 帧，10 段共 **404 帧**）。
- **智驾数据异常排查四步 SOP（先数后业 + 看原图）**：
  1. **代码与总量对账**：核对导出 `sum(ann_count) == len(nusc.sample_annotation)`（18,538）且无重复 `sample_token`、计数器未放进内层循环；
  2. **原始明细查重**：查高值帧内 `ann_token` / `instance_token` 是否重复、核对 `visibility_token == '1'` 字符串口径与全局加总占比；
  3. **前后帧连续性 + 类别拆解**：看异常帧（如 `scene-0061` 第 19 帧 156 框）前后相邻帧是否平滑上升再回落（突变多为脏数据），并拆行人/车辆/锥桶构成；
  4. **实景原图回放眼见为实**：调出该帧 `CAM_FRONT` 真实照片与 `description` 交叉印证（智驾评测的终极铁证）。
- 🔗 **跨表直跳**：多表关联防暴涨见 [脏维表先去重防行数暴涨](./sql.md#脏维表先去重防行数暴涨) 与 [宽长表变形与多表合并-concat-merge](./pandas_python.md#宽长表变形与多表合并-concat-merge)｜异动排查通用框架见 [异动排查三步法先数后业](./business_metrics.md#异动排查三步法先数后业)｜速度与滑窗计算见 [多车分车滑窗-rolling](./pandas_python.md#多车分车滑窗-rolling) 与 [相邻单步差与环比-LAG](./sql.md#相邻单步差与环比-lag)｜`assert` 帧数校验见 [assert出厂安检门](./pandas_python.md#assert出厂安检门)。

### 关键帧距与2Hz丢帧质检口径

#### 最近目标距离与合法空值骨架
- **底层原理**：`ego_pose['translation']` 与 `sample_annotation['translation']` 同在全局地图坐标系，可直接用 $(x,y)$ 平面勾股定理计算水平中心距；无目标帧必须落成 `None`/`NaN`（合法空值），让 Pandas `.mean()` 自动跳过不污染均值。
```python
ped_dists, veh_dists = [], []          # 1. 每帧在 for 门外新建空列表（切断上一帧残留）
for ann_token in sample["anns"]:
    ann = nusc.get("sample_annotation", ann_token)
    dist = ((ego_x - ann["translation"][0]) ** 2 + (ego_y - ann["translation"][1]) ** 2) ** 0.5
    if ann["category_name"].startswith("human.pedestrian"):
        ped_dists.append(dist)
    elif ann["category_name"].startswith("vehicle."):
        veh_dists.append(dist)
# 2. 必须在 for 门外再取 min，且加非空保护防 min([]) 报 ValueError
min_ped_dist = min(ped_dists) if ped_dists else None
min_veh_dist = min(veh_dists) if veh_dists else None
```
- ❌ **三大高频翻车点**：① 初始值设 `0`（0 黑洞把所有正距离吞成 0）或 `999999`（无目标帧把全局均距拉爆）；② 把 `min(...)` 缩进写进 `for` 门内（遇空旷 0 框帧沿用上一帧旧值）；③ 直接调 `min([])` 崩盘。

#### 分场景2Hz丢帧质检与Pandas面具避坑
```python
df = df.sort_values(["scene_name", "frame_idx"])
df["dt_s"] = df.groupby("scene_name")["timestamp_s"].diff()  # 必分场景作差，防跨场景相减！
assert df["dt_s"].isna().sum() == df["scene_name"].nunique() # 首帧空值数 == 场景数(10)
assert (df["dt_s"].dropna() > 0).all()                       # 杜绝 dt_s <= 0 时间倒流/重复帧
df_bad = df[(df["dt_s"] < 0.4) | (df["dt_s"] > 0.6)]         # NaN比较天然为False，禁塞dropna()进面具
```
- **物理判定红线**：20Hz 激光雷达转 1 圈 `0.05s`，2Hz 约隔 10 圈取关键帧；8–12 圈（`0.40–0.60s`，含亚毫秒抖动如 `0.3992s`）属正常硬件节拍波动，**真正丢帧看 `dt_s > 0.75s` / `0.80s`（接近翻倍 1.0s）**，时间倒流/重复帧看 **`dt_s <= 0`**。后续算自车速度 $v = \Delta s / \Delta t$ 必须逐帧除以真实 `dt_s`，禁偷懒固定除 `0.5`（否则 `0.40s` 帧车速虚高 25%）。
- ❌ **Pandas 索引对齐坑**：`df[df["dt_s"].dropna() < 0.4]` 会把 394 行面具套到 404 行表上直接报 `IndexingError: Unalignable boolean Series`；直接写 `df[(df["dt_s"] < 0.4) | (df["dt_s"] > 0.6)]` 即可。

#### 360度全景标注口径局限与近距四步定性SOP
- **为什么前视图远少于 156 框？** `CAM_FRONT` 仅覆盖车头约 `70°` 视野，而 `sample['anns']` 是车顶 360° 激光雷达 + 6 相机合标的**全景 360° 障碍物**（车侧、车后、遮挡远目标均在其中）。
- **2D 欧氏距离 `min_veh_dist` 做前向追尾分析的 3 大局限**：① **360° 不分方向**（把旁车道并排/后车误报成追尾）；② **未扣两车尺寸**（中心距 ≠ 车壳净空）；③ **`vehicle.*` 混入两轮弱势目标**（`bicycle` / `motorcycle` 须与四轮机动车拆口径）。
- **近距极值（如 `3.03m`）四步排查铁序（先廉价排假警报，最后才动算法！）**：
  1. **查代码口径与前后帧连续性**：核对无计算错位、看前后 2 帧距离是否平滑变化（瞬间单帧跳变多为标注/定位噪声）；
  2. **查车速 + 方位 + 类别**：先看自车是否路口等红灯静止/低速挪车、目标在旁车道/后方还是正前方同车道、是否为两轮车；
  3. **调原图眼见为实**：`matplotlib.use("Agg")` + `nusc.render_sample_data(cam_token, out_path=...)` 出图实锤（后台 `Agg` 模式遇 `plt.show()` 的 `UserWarning` 无害，批量出图记得 `plt.close('all')`）；
  4. **升级定性提单**：确认为“正前方同车道 + 较高车速”真高危后，再归因外部 Cut-in 或自家感知/规控策略提单给算法团队。
- 🔗 **跨表直跳**：Pandas 布尔筛选见 [二维切片与布尔筛选](./pandas_python.md#二维切片与布尔筛选)｜合法空值见 [合法空值通行证与先删后填](./pandas_python.md#合法空值通行证与先删后填)｜分车滑窗见 [多车分车滑窗-rolling](./pandas_python.md#多车分车滑窗-rolling)｜通用排查见 [异动排查三步法先数后业](./business_metrics.md#异动排查三步法先数后业)。

### 自车运动学特征与急刹三证核验

#### 分场景速度加速度骨架与合法空值守恒
- **底层原理**：每段场景必须按 `['scene_name', 'frame_idx']` 升序并**分场景 `groupby('scene_name').diff()`**（防后 9 个场景首帧把上段尾帧与下段首帧硬相减造出“跨时空瞬移”脏数据）；速度与加速度必须除以逐帧真实 `dt_s`（禁除固定 `0.5`）。
- **合法空值数量铁律（10 段场景共 404 帧）**：
  - 速度 `ego_speed_mps = ds_m / dt_s`：每段**第 1 帧**无 `ds/dt` → 全表恰好 **`10`** 个 `NaN`（有效 394 帧）；
  - 加速度 `ego_acc_mps2 = dv_mps / dt_s`：第 2 帧才算出首个速度、第 3 帧才有首个速度差，故每段**前 2 帧**无加速度 → 全表恰好 **`20`** 个 `NaN`（有效 384 帧）。
```python
df = df.sort_values(['scene_name', 'frame_idx']).reset_index(drop=True)
df['dx_m'] = df.groupby('scene_name')['ego_x'].diff()
df['dy_m'] = df.groupby('scene_name')['ego_y'].diff()
df['ds_m'] = (df['dx_m'] ** 2 + df['dy_m'] ** 2) ** 0.5   # 禁写 ** 1/2（乘方优先于除法！）
df['ego_speed_mps'] = df['ds_m'] / df['dt_s']
df['ego_speed_kmh'] = df['ego_speed_mps'] * 3.6
df['ego_acc_mps2'] = df.groupby('scene_name')['ego_speed_mps'].diff() / df['dt_s']
df['is_hard_brake'] = df['ego_acc_mps2'] <= -3.0          # NaN 比较自动为 False，无需写 if

# 拆口径守恒校验：两轮车(bicycle/motorcycle) + 其余四轮机动车 == vehicle_count
assert (df['two_wheeler_count'] + df['four_wheeler_count'] == df['vehicle_count']).all()
assert df['ego_speed_mps'].isna().sum() == 10 and df['ego_acc_mps2'].isna().sum() == 20
assert ((df['ego_speed_kmh'].dropna() >= 0) & (df['ego_speed_kmh'].dropna() <= 144)).all()
```
- **运动态降噪实测效果（`v1.0-mini`）**：叠加行驶门槛 `ego_speed_mps >= 2.0`（≥ 7.2 km/h）并拆两轮/四轮后，近距（`< 5m`）四轮车从 `88` 帧骤降至 **`19` 帧**（砍掉 **78.4%** 红灯/拥堵静止跟车假警报），两轮车 `0` 帧，但近距行人 **`14` 帧一帧未少**（100% 在运动中，实景核查优先级最高；仍需警惕 360° 中心距混入路边人行道）。

#### 急刹单帧质疑三证据复核SOP
- **场景**：2Hz 关键帧筛出单帧急减速（如 `scene-0103` 第 13 帧，`dt=0.399s`, `v=18.89 km/h`, `a=-3.25 m/s²`），算法团队质疑“这是 0.4s 短间隔抖动算出来的假急刹”。
- ❌ **只靠单张静态照片反驳**：静态照片只能证明“前方有无路况动机”，**证明不了车速到底有没有真掉下来**。
- ✅ **一锤定音三证据铁序**：
  1. **连续多帧速度曲线判毛刺（最快最廉价）**：拉出第 `11–15` 帧连续 5 帧的 `ego_speed_kmh` 与 `ego_acc_mps2`——若呈现“先虚高、骤降、下一帧瞬间反弹”的锯齿 V 型多为定位/短 `dt` 噪声；若车速持续单调下降且相邻多帧为负加速度，则高度指向真刹车；
  2. **高频底层数据交叉复核（智驾评测加分项）**：回查 `sample_data` 中 **20Hz（50ms）`sweeps` 密集连拍 `ego_pose`**（实车工程查 CAN 总线轮速 / IMU 纵向加速度），彻底击穿 2Hz 抽样抖动质疑；
  3. **连续多帧实景图动机定性**：调出第 `12–14` 帧连续 `CAM_FRONT` 照片 + `description` 核实前方是否存在行人横穿、前车刹车灯亮或路口抢行切入，打包证据后再决定提单或修滤波口径。
- 🔗 **跨表直跳**：Pandas 排序空值沉底与定向 `dropna(subset)` 避坑见 [静默算错数三大高频坑](./pandas_python.md#静默算错数三大高频坑)｜出厂强校验见 [assert出厂安检门](./pandas_python.md#assert出厂安检门)｜通用先数后业排查见 [异动排查三步法先数后业](./business_metrics.md#异动排查三步法先数后业)。

#### 高频sweeps轨迹与近似TTC口径边界
- **20Hz `sample_data` 链表骨架（区间遍历防丢尾帧）**：
```python
cur = nusc.get('sample', start_sample_tok)['data']['LIDAR_TOP']
end = nusc.get('sample', end_sample_tok)['data']['LIDAR_TOP']
while cur != '':
    sd = nusc.get('sample_data', cur)
    pose = nusc.get('ego_pose', sd['ego_pose_token'])
    rows.append({'ts': pose['timestamp'] / 1e6, 'x': pose['translation'][0], 'y': pose['translation'][1]})
    if cur == end: break                 # 先收集完尾帧再停机！
    cur = sd['next']
```
- **高频微分噪声与相位边界**：
  - ❌ **把 20Hz 未滤波单帧差分（如 `-7.57 m/s²`）直接报成极限急刹**：`dt = 0.05s` 极短，2–3cm 定位抖动经二次微分（除以 $dt^2 = 0.0025$）会放大成剧烈锯齿假毛刺；
  - ✅ **正确做法**：看 20Hz **连续速度趋势 + 跨帧整体平均减速度**（如 `scene-0103` 20Hz 整段 `-2.74 m/s²`、中位数 `-2.66 m/s²`）、滑动窗口平滑或实车 CAN/IMU 原始加速度；另后向差分存在半帧相位滞后（2Hz 速度曲线略偏高于 20Hz 同刻瞬时速）。
- **nuScenes 代理安全指标与静态近似 TTC 口径**：
  - **为什么不能算真实 MPI / 接管率**：`nuScenes` 是人类司机全程手开路测数据，**无自动驾驶接管标记（`takeover`）**；工程上改用**代理安全事件率**（急刹率、运动中近距行人/四轮车帧占比）衡量风险密度。
  - **近似静态 TTC（`approx_ttc_s`）**：仅对运动帧 `ego_speed_mps >= 2.0` 用 `(min_obj_dist / ego_speed_mps).where(ego_speed_mps >= 2.0)` 作保守下界初筛；全静止/挪车场景（如 `scene-0553`/`scene-1100`，虽有千余目标框但 0 帧达速）保持合法 `NaN` 严禁填 0；对外必须声明 **3 大物理局限**：① 360° 距不分方向（旁车道/侧后方人行道误报）；② 未算相对速度 $\Delta v$（假设对方静止）；③ 未扣车身半长半宽。
  - **先看图再定性铁律**：未核查 `CAM_FRONT` 实景图前，严禁对低 TTC 异常场景（如 `scene-0796` `0.269s`）凭空断定“无参考价值”；必须拉图复核后再决定归入假警报改口径（转自车坐标系 $x_{\text{ego}} > 0, |y_{\text{ego}}| < 2\text{m}$）还是升入高优 Corner Case 池。
- 🔗 **跨表直跳**：安检门 `.any()` 断电与均值套比率避坑见 [静默算错数三大高频坑](./pandas_python.md#静默算错数三大高频坑)｜业务分母守恒与先核表见 [交卷四关秒检与五秒核表](./business_metrics.md#交卷四关秒检与五秒核表)。

#### 自车坐标系投影与三轮降噪漏斗
- **底层原理（全局地图坐标 → 自车右手系 `+x` 前 / `+y` 左）**：360° 欧氏距离不分前后左右，会把相邻车道并行超车（如 `scene-0796` `f32`，`front_x=-0.031m, side_y=-3.301m` 触发伪 TTC `0.269s`）误报为追尾。必须对每帧全部 `anns` 先平移（**目标 − 自车**）再逆旋转车头偏航角 `yaw`，把**方向过滤与距离聚合绑定在同一个目标上**（防拿路边 2.5m 的 A 拼正前方 12m 的 B 张冠李戴），且每列只存**标量连续值**（禁把列表塞进 CSV 单元格）。
```python
from pyquaternion import Quaternion
import math

yaw = Quaternion(ego_pose['rotation']).yaw_pitch_roll[0]        # 弧度制 rad，直接喂 cos/sin
dx = ann['translation'][0] - ego_pose['translation'][0]          # 必为 目标 - 自车！写反则前后左右全倒
dy = ann['translation'][1] - ego_pose['translation'][1]
dist = (dx ** 2 + dy ** 2) ** 0.5
front_x = dx * math.cos(yaw) + dy * math.sin(yaw)                # > 0 在车前
side_y  = -dx * math.sin(yaw) + dy * math.cos(yaw)               # > 0 在车左，< 0 在车右
assert abs((front_x ** 2 + side_y ** 2) ** 0.5 - dist) < 1e-6    # 必套 abs()！仅保长，拦不住 180° 反向
```
- **方向防反 3 招兜底（因平方保长拦不住 `ego - ann` 反向坑）**：① **航向互验**：运动帧 `atan2(dy_m, dx_m)` 对比 `yaw` 中位差接近 `0°`（`v1.0-mini` 实测 `0.46°`）；② **特例单测**：设车朝正北 `yaw=π/2`，验 `(0,5)→(+5,0)` 与 `(-2,0)→(0,+2)`；③ **真图视觉互证**：抽 2–3 帧 `CAM_FRONT` 核对目标左右方位。
- **严格子集三轮漏斗与误报-漏报权衡**：
  - ❌ **漏斗倒挂**：第 2 轮用欧氏 `< 5m`、第 3 轮改用 `front_x < 5 & |side_y| <= 2` 会让 `(4.8, 1.9)` 欧氏 `5.16m` 倒挂；
  - ✅ **严格子集口径**：轮 1 全量欧氏 `< 5m` → 轮 2 运动态 `v >= 2.0` → 轮 3 叠加前向同车道欧氏 `min_front_*_dist < 5m`（`v1.0-mini` 实测四轮 `88 → 19 (-78.4%) → 0`，行人 `14 → 14 → 0`；前向 `10m` 窗口四轮 3 帧、行人 0 帧）；
  - **角色差异化走廊（M10 规则依据）**：抽检被过滤集（FN 审计）实锤 `±2.0m` 100% 剔除了相邻车道车辆（`~3.3m`），但也误杀了夜间路边高危行人（`scene-1094` f29–30 `side_y ≈ +2.9m`）；工程须分角色调参（车 `±2.0m` + 前向 `10–15m`/前向 TTC；行人放宽至 `±3.5m` + 车速/夜间分级）。
- 🔗 **跨表直跳**：带空值 `assert` 与筛选后误用原表避坑见 [静默算错数三大高频坑](./pandas_python.md#静默算错数三大高频坑)｜先数后业排查见 [异动排查三步法先数后业](./business_metrics.md#异动排查三步法先数后业)。

#### M10分角色规则挖掘与SQLite三表
- **三表星型/主明细粒度与主外键（`out/nuscenes.db`）**：
  - `scenes`（10×17，1 行 = 1 场景，主键 `scene_token`；❌ 禁拿 `first_sample_token` 关联帧表，否则丢失其余 394 帧；`groupby(..., as_index=False)` 防主键卡进索引被 `to_sql(..., index=False)` 扔掉）；
  - `frame_metrics`（404×41，1 行 = 1 关键帧，主键 `sample_token`，外键 `scene_token`；新增 `is_night`、`heavy_occluded_ratio`、`front_thw_s` 与回源重算的 `±3.5m` 宽走廊行人列 `min_wide_front_ped_dist`）；
  - `mined_cases`（91×13，**1 帧 × 1 命中规则 = 1 行**长表，主键 `case_id`，外键 `sample_token` / `scene_token`，联合唯一 `(sample_token, rule_type)`；禁把多规则拼成逗号串）。
- **分角色阈值工程校准与报警可解释性**：
  - **4 类规则实测分布（`v1.0-mini`）**：`hard_brake`（`<= -3.0` 高 / `-2.0` 中 → 1+5）、`near_wide_pedestrian`（`v>=2.0` 且 `±3.5m` 走廊 `<5m` 高 / `<10m` 中 → 3+3，成功捞回 `scene-1094` f29 `4.49m` 夜间行人）、`close_front_follow`（`v>=2.0` 且 `front_x<=10m` 或 `front_thw_s<1.8s` 高 / `<2.0s` 中 → 20+12）、`heavy_occlusion_dense`（防小分母加 `ann_count>=30` 且占比 `>=50%` 高 / `>=40%` 中 → 6+41；❌ 盲设 `>20%` 会把 68% 全量帧报废）。
  - **THW 自适应 vs 绝对距离硬底线**：巡航主尺子用车速自适应的 `front_thw_s = front_x / v_ego`（2 秒车距红线）；绝对距离 `<= 10m` 仅作低速防贴脸 `high` 兜底（不加 `10–15m` `medium` 防误报低速正常跟车）。
  - **报警可解释性（Auditability）**：同属 `close_front_follow / high` 的 `x_hit` 与 `thw_high` 须拆成互斥 `if / elif` 分别记录真实触发指标（防低速 `8.5m / THW 2.04s` 写出 `high: front_thw_s=2.04` 的自相矛盾脏记录）；4 类规则间用 4 个独立 `if` 允许同帧多命中，单类内用 `if / elif` 锁死联合唯一。
- **两大必考 SQL 与业务归因陷阱**：
  - ❌ **1:N `LEFT JOIN` 算异常帧占比未去重**：`frame_metrics`（404 行）左连 `mined_cases`（91 行含 3 帧双命中）会膨胀成 **407 行**，直接 `COUNT(m.case_id)/COUNT(f.sample_token)` 算成 `91/407` 分子分母双错！✅ 必用 `COUNT(DISTINCT m.sample_token) * 1.0 / COUNT(DISTINCT f.sample_token)`（`88/404 = 21.8%`）或先在 CTE 去重成 1:1 再连。
  - ❌ **看到 `scene-1077` 命中 31 帧直接全提单追尾 Bug**：① **`front_thw_s` 是静态车头时距（未减前车速度 `v_lead`）**，前车同速 54 km/h 稳态跟车（连续 29 帧稳在 ~24m）时真动态 TTC $\to \infty$；② **连续帧归并**：连续 29 帧仅算 **1 个场景级跟车片段**，禁按帧提 30 个 Bug 轰炸算法；③ 必先核真图 + 确认是否智驾激活态（非人类手开）+ 补算 $\Delta v$ 后再分级提单。
- 🔗 **跨表直跳**：Pandas 防除 0 与合法空值见 [合法空值通行证与先删后填](./pandas_python.md#合法空值通行证与先删后填)｜1:N 联表防膨胀与去重见 [JOIN与LEFT-JOIN防坑](./sql.md#join与left-join防坑)｜业务排查四关见 [异动排查三步法先数后业](./business_metrics.md#异动排查三步法先数后业)。

---

## Streamlit交互与真图回放

- *(规划于 `01/05–01/17` M11–M12 阶段增量沉淀：Streamlit 3 板块布局、`render_sample_data` 真图回放缓存、自然语言问数护栏与公网部署 checklist)*

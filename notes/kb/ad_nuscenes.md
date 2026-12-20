	# 智驾数据评测与 nuScenes / Data+AI 架构速查

> **返回总导航**：[_index.md](./_index.md)
> **定位**：服务 2027 春招王牌主项目（M8–M12：`nuScenes` 智驾数据挖掘 + Streamlit 回放 + LLM 异常诊断）与车企智驾数据评测岗面试深挖。

## 三分钟考前速览

> **本表秒跳**：[智驾指标口径](#核心指标口径与警戒线) ｜ [min-ttc合法空值](#min-ttc合法空值避坑) ｜ [Data+AI防幻觉](#确定性计算与llm解耦) ｜ [nuScenes五表地图](#五表关系总地图与粒度) ｜ [表容器与全列注释](#常用表容器骨架与逐列中文注释) ｜ [传感器时间异步](#多传感器时间异步与lidar基准) ｜ [Streamlit回放](#streamlit交互与真图回放)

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
|---|---|---|---|---|---|---:|
| `ef63a697` | `ca9a282c` | `human.pedestrian.adult` | `'1'` *(重度遮挡)* | `[373.26, 1130.42, 0.8]` | `[0.62, 0.67, 1.64]` | 1 |
| `6b89da9b` | `ca9a282c` | `human.pedestrian.adult` | `'2'` *(中度遮挡)* | `[378.89, 1153.35, 0.86]` | `[0.78, 0.77, 1.71]` | 2 |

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

*(后续 M9 运动学质检、M10 Corner Case 规则与 SQLite 3 表将于对应阶段增量补齐。)*

---

## Streamlit交互与真图回放

- *(规划于 `01/05–01/17` M11–M12 阶段增量沉淀：Streamlit 3 板块布局、`render_sample_data` 真图回放缓存、自然语言问数护栏与公网部署 checklist)*

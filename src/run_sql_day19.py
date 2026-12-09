import sqlite3
import sys
import pandas as pd


def build_conn():
    """在内存中构建 Day 19 实战所需的真实数据表。"""
    conn = sqlite3.connect(":memory:")

    frames_full = pd.read_csv("out/blackbox4_clean.csv")
    frame_cols = [
        "frame_id",
        "car_id",
        "timestamp",
        "weather",
        "road_type",
        "ego_speed",
        "min_ttc",
        "is_takeover",
    ]
    road_frames = frames_full[frame_cols]
    road_frames.to_sql("road_frames", conn, index=False, if_exists="replace")

    car_cfg = pd.read_csv("data/blackbox4_car_config.csv")
    car_cfg.to_sql("raw_car_cfg", conn, index=False, if_exists="replace")

    car_cfg["car_id"] = car_cfg["car_id"].astype(str).str.strip().str.upper()
    car_cfg = car_cfg.drop_duplicates(subset=["car_id"], keep="first").reset_index(drop=True)
    assert len(car_cfg) == 6, f"配置表去重后行数异常: {len(car_cfg)}"
    car_cfg.to_sql("car_cfg", conn, index=False, if_exists="replace")

    used_cars = pd.read_csv("out/car_clean.csv")
    used_cars.to_sql("used_cars", conn, index=False, if_exists="replace")

    # 补充 4 条维保记录（刻意留出未保养车辆，用于练习 NOT EXISTS / LEFT JOIN）
    car_maintenance = pd.DataFrame(
        [
            {"car_id": "C01", "last_check_date": "2026-11-28", "workshop": "上海嘉定站"},
            {"car_id": "C03", "last_check_date": "2026-11-30", "workshop": "深圳南山站"},
            {"car_id": "C05", "last_check_date": "2026-12-01", "workshop": "上海嘉定站"},
            {"car_id": "C06", "last_check_date": "2026-12-01", "workshop": "上海浦东站"},
        ]
    )
    car_maintenance.to_sql("car_maintenance", conn, index=False, if_exists="replace")

    return conn


def main():
    sql_path = sys.argv[1] if len(sys.argv) > 1 else "sql/day19_practice.sql"
    with open(sql_path, "r", encoding="utf-8") as f:
        raw_sql = f.read()

    # 去掉纯注释行后再按分号拆分语句
    clean_lines = [
        line for line in raw_sql.splitlines() if not line.strip().startswith("--")
    ]
    statements = [s.strip() for s in "\n".join(clean_lines).split(";") if s.strip()]

    if not statements:
        print(f"请先在 {sql_path} 中写出 SQL 查询，再运行本脚本。")
        return

    conn = build_conn()
    try:
        for idx, stmt in enumerate(statements, start=1):
            print(f"\n=== 第 {idx} 条 SQL 执行结果 ===")
            res = pd.read_sql_query(stmt, conn)
            print(res.to_string(index=False))
            print(f"（共返回 {len(res)} 行）")
    finally:
        conn.close()


if __name__ == "__main__":
    main()

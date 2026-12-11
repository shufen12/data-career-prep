import os
import sqlite3
import sys
import pandas as pd


def main():
    db_path = "out/cars.db"
    if not os.path.exists(db_path):
        print(f"未找到数据库文件 {db_path}，请先运行 python src/build_cars_db.py 建库。")
        return

    sql_path = sys.argv[1] if len(sys.argv) > 1 else "sql/day21_cte_window.sql"
    with open(sql_path, "r", encoding="utf-8") as f:
        raw_sql = f.read()

    clean_lines = [
        line for line in raw_sql.splitlines() if not line.strip().startswith("--")
    ]
    statements = [s.strip() for s in "\n".join(clean_lines).split(";") if s.strip()]

    if not statements:
        print(f"请先在 {sql_path} 中写出 SQL 查询，再运行本脚本。")
        return

    conn = sqlite3.connect(db_path)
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

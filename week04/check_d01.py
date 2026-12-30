"""W4D1 验收脚本：检查 week04/d01.py 里的 10 条 SQL。

运行：py week04/check_d01.py
目标：10/10 全 PASS
"""
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from d01 import DB, QUERIES  # noqa: E402

REF = {
    "q1": ("SELECT name, age FROM students", False),
    "q2": ("SELECT id, name, gender, class_name, age, city FROM students WHERE class_name = '一班'", False),
    "q3": ("SELECT name, age FROM students WHERE age >= 19", False),
    "q4": ("SELECT name, class_name, city FROM students WHERE city = '大连' AND gender = '女'", False),
    "q5": ("SELECT name, age FROM students WHERE age BETWEEN 19 AND 20", False),
    "q6": ("SELECT name, class_name FROM students WHERE class_name NOT IN ('一班', '二班')", False),
    "q7": ("SELECT name FROM students WHERE name LIKE '%三'", False),
    "q8": ("SELECT id, name, age FROM students ORDER BY age DESC, id ASC", True),
    "q9": ("SELECT name, age FROM students ORDER BY age DESC LIMIT 3", True),
    "q10": ("SELECT name, age, city FROM students WHERE age BETWEEN 18 AND 19 AND city = '大连' ORDER BY age ASC LIMIT 2", True),
}


def expected(sql, ordered):
    conn = sqlite3.connect(DB)
    try:
        rows = conn.execute(sql).fetchall()
    finally:
        conn.close()
    return rows if ordered else sorted(rows)


def main():
    passed = 0
    for key, (ref_sql, ordered) in REF.items():
        sql = QUERIES.get(key, "").strip().rstrip(";")
        exp = expected(ref_sql, ordered)
        if not sql:
            print(f"{key}: TODO")
            continue
        conn = sqlite3.connect(DB)
        try:
            got = conn.execute(sql).fetchall()
        except Exception as e:
            print(f"{key}: FAIL（SQL 报错：{e}）")
            continue
        finally:
            conn.close()
        got_cmp = got if ordered else sorted(got)
        if got_cmp == exp:
            print(f"{key}: PASS")
            passed += 1
        else:
            print(f"{key}: FAIL")
            print(f"    你的结果：{got_cmp[:5]}")
            print(f"    期望结果：{exp[:5]}")
    print(f"\n{passed}/{len(REF)} 全 PASS" if passed == len(REF) else f"\n{passed}/{len(REF)}，还有没过的")


if __name__ == "__main__":
    main()

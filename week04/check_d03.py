"""W4D3 验收脚本：检查 week04/d03.py 里的 10 条 SQL。

运行：py week04/check_d03.py
目标：10/10 全 PASS
"""
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from d03 import DB, QUERIES  # noqa: E402

REF = {
    "q1": (
        "SELECT s.name, SUM(sc.score) FROM students s JOIN scores sc ON s.id = sc.student_id "
        "GROUP BY s.id, s.name ORDER BY SUM(sc.score) DESC, s.id ASC",
        True,
    ),
    "q2": (
        "SELECT s.name, sc.score FROM students s JOIN scores sc ON s.id = sc.student_id "
        "WHERE sc.subject = '语文' ORDER BY sc.score DESC, s.id ASC",
        True,
    ),
    "q3": (
        "SELECT s.class_name, ROUND(AVG(sc.score), 1) FROM students s JOIN scores sc ON s.id = sc.student_id "
        "WHERE sc.subject = '英语' GROUP BY s.class_name ORDER BY AVG(sc.score) DESC",
        True,
    ),
    "q4": (
        "SELECT s.name, sc.subject, sc.score FROM students s JOIN scores sc ON s.id = sc.student_id "
        "WHERE s.city = '大连' ORDER BY s.id ASC, sc.subject ASC",
        True,
    ),
    "q5": (
        "SELECT s.name, SUM(sc.score), ROUND(AVG(sc.score), 1) FROM students s JOIN scores sc ON s.id = sc.student_id "
        "GROUP BY s.id, s.name ORDER BY AVG(sc.score) DESC, s.id ASC",
        True,
    ),
    "q6": (
        "SELECT s.name, sc.level FROM students s JOIN scholarships sc ON s.id = sc.student_id ORDER BY s.id ASC",
        True,
    ),
    "q7": (
        "SELECT s.name, sc.level FROM students s LEFT JOIN scholarships sc ON s.id = sc.student_id ORDER BY s.id ASC",
        True,
    ),
    "q8": ("SELECT level, COUNT(*) FROM scholarships GROUP BY level ORDER BY level ASC", True),
    "q9": (
        "SELECT s.name FROM students s LEFT JOIN scholarships sc ON s.id = sc.student_id "
        "WHERE sc.level IS NULL ORDER BY s.id ASC",
        True,
    ),
    "q10": (
        "SELECT s.name, SUM(sc.score) FROM students s JOIN scores sc ON s.id = sc.student_id "
        "GROUP BY s.id, s.name HAVING SUM(sc.score) > 250 ORDER BY SUM(sc.score) DESC, s.id ASC",
        True,
    ),
}


def expected(sql, ordered):
    conn = sqlite3.connect(DB)
    try:
        rows = conn.execute(sql).fetchall()
    finally:
        conn.close()
    return rows if ordered else sorted(rows, key=lambda r: tuple(str(x) for x in r))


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
        got_cmp = got if ordered else sorted(got, key=lambda r: tuple(str(x) for x in r))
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

"""W4D2 验收脚本：检查 week04/d02.py 里的 10 条 SQL。

运行：py week04/check_d02.py
目标：10/10 全 PASS
"""
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from d02 import DB, QUERIES  # noqa: E402

REF = {
    "q1": ("SELECT COUNT(*) FROM scores", False),
    "q2": ("SELECT MAX(score), MIN(score) FROM scores WHERE subject = '语文'", False),
    "q3": ("SELECT subject, COUNT(*) FROM scores GROUP BY subject", False),
    "q4": ("SELECT student_id, SUM(score) FROM scores GROUP BY student_id ORDER BY SUM(score) DESC, student_id ASC", True),
    "q5": ("SELECT subject, ROUND(AVG(score), 1) FROM scores GROUP BY subject HAVING ROUND(AVG(score), 1) >= 75", False),
    "q6": ("SELECT class_name, COUNT(*) FROM students GROUP BY class_name", False),
    "q7": ("SELECT subject, MAX(score) FROM scores GROUP BY subject", False),
    "q8": ("SELECT student_id, ROUND(AVG(score), 1) FROM scores GROUP BY student_id HAVING AVG(score) > 85 ORDER BY AVG(score) DESC", True),
    "q9": ("SELECT city, COUNT(*) FROM students GROUP BY city ORDER BY COUNT(*) DESC, city ASC", True),
    "q10": ("SELECT subject, COUNT(*), ROUND(AVG(score), 1) FROM scores WHERE score >= 85 GROUP BY subject", False),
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

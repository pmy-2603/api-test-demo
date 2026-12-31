"""W4D4 验收脚本：检查 week04/d04.py 里的 10 条 SQL。

运行：py week04/check_d04.py
目标：10/10 全 PASS

做法：每道题都在全新的 school.db 副本上各跑一遍
（你的 SQL 和参考答案各用一个独立副本），再比较三张表的结果。
scores 表的新增行 id 自动生成，比较时忽略 id 列。
"""
import shutil
import sqlite3
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from d04 import DB, TASKS  # noqa: E402

REF = {
    "t1": "INSERT INTO students VALUES (13, '测试员', '男', '三班', 22, '大连');",
    "t2": "INSERT INTO scores (student_id, subject, score) VALUES (13, '语文', 90), (13, '数学', 85), (13, '英语', 80);",
    "t3": "INSERT INTO students (id, name) VALUES (14, '临时生');",
    "t4": "UPDATE students SET age = 23, city = '沈阳' WHERE id = 13;",
    "t5": "UPDATE students SET age = age + 1 WHERE class_name = '三班';",
    "t6": "UPDATE scores SET score = score + 5 WHERE subject = '英语';",
    "t7": "DELETE FROM scores WHERE score < 60;",
    "t8": "DELETE FROM scores WHERE student_id IN (10, 12);",
    "t9": "DELETE FROM scores WHERE student_id = 12; DELETE FROM students WHERE id = 12;",
    "t10": "BEGIN; INSERT INTO students (id, name) VALUES (99, '回滚测试'); ROLLBACK;",
}


def state_of(sql):
    tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
    tmp.close()
    shutil.copy(DB, tmp.name)
    conn = sqlite3.connect(tmp.name)
    try:
        conn.executescript(sql)
        conn.commit()
        students = sorted(conn.execute("SELECT * FROM students").fetchall())
        scores = sorted(
            conn.execute("SELECT student_id, subject, score, exam_date FROM scores").fetchall()
        )
        scholarships = sorted(conn.execute("SELECT * FROM scholarships").fetchall())
        return {"students": students, "scores": scores, "scholarships": scholarships}
    finally:
        conn.close()
        Path(tmp.name).unlink(missing_ok=True)


def main():
    passed = 0
    for key, ref_sql in REF.items():
        sql = TASKS.get(key, "").strip()
        if not sql:
            print(f"{key}: TODO")
            continue
        try:
            got = state_of(sql)
        except Exception as e:
            print(f"{key}: FAIL（SQL 报错：{e}）")
            continue
        exp = state_of(ref_sql)
        diff = [t for t in exp if got[t] != exp[t]]
        if not diff:
            print(f"{key}: PASS")
            passed += 1
            continue
        print(f"{key}: FAIL")
        for t in diff:
            print(f"    {t} 你的结果（前 5 行）：{got[t][:5]} 共 {len(got[t])} 行")
            print(f"    {t} 期望结果（前 5 行）：{exp[t][:5]} 共 {len(exp[t])} 行")
    print(f"\n{passed}/{len(REF)} 全 PASS" if passed == len(REF) else f"\n{passed}/{len(REF)}，还有没过的")


if __name__ == "__main__":
    main()

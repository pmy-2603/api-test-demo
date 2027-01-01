"""W4D4 增删改（INSERT / UPDATE / DELETE）+ 测试数据清理：10 题。

做法：
1. 看 week04/D4-增删改与事务.md；
2. 把每条 SQL（可以是一条，也可以是用英文分号隔开的多条）填到 TASKS 对应的空字符串里；
3. 运行 py week04/d04.py 看操作后各表行数；
4. 运行 py week04/check_d04.py 验收，目标 10/10 全 PASS。

每道题都会在一份全新的 school.db 副本上单独执行，互不影响；
不用担心改坏库，写错了重跑一次就行。

表：
  students(id, name, gender, class_name, age, city)     12 行
  scores(id, student_id, subject, score, exam_date)     36 行（exam_date 默认 '2026-12-20'）
  scholarships(student_id, level, amount)               3 行
"""

import shutil
import sqlite3
import tempfile
from pathlib import Path

DB = Path(__file__).with_name("school.db")

TASKS = {
    "t1": "insert into students values (13,'测试员','男','三班',22,'大连')",  # 新增一名学生：id=13，姓名“测试员”，男，三班，22 岁，城市大连（6 列都写）
    "t2": "insert into scores(student_id,subject,score) values (13,'语文',90),(13,'数学',85),(13,'英语',80)",  # 给 13 号新生补上三门成绩：语文 90、数学 85、英语 80；不写 exam_date，用默认值
    "t3": "insert into students(id,name) values(14,'临时生')",  # 新增一名学生，只给 id=14、姓名“临时生”，其余列不填（应为 NULL）
    "t4": "update students set age = 23,city = '沈阳' where id = 13",  # 把 13 号学生“测试员”的年龄改成 23、城市改成沈阳
    "t5": "update students set age = age+1 where class_name = '三班'",  # 三班所有学生的年龄都加 1 岁
    "t6": "update scores set score = score+5 where subject = '英语'",  # 所有英语成绩各加 5 分
    "t7": "delete from scores where score < 60",  # 删除分数低于 60 的成绩记录
    "t8": "delete from scores where student_id in (10,12)",  # 删除学号为 10 和 12 的所有成绩记录
    "t9": "delete from scores where student_id = 12; delete from students where id = 12",  # 删除 12 号学生，并且把她的成绩一起删掉（两条 DELETE，注意先后）
    "t10": "begin;"
           "insert into students(id,name) values (99,'回滚测试');"
           "rollback;",  # 用事务试一次：开始事务 → 插入 id=99、姓名“回滚测试”的学生 → 回滚，最后不能多出这个人
}


def run_task(sql):
    """在临时副本上执行，返回 (各表行数, students 最后两行)。"""
    tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
    tmp.close()
    shutil.copy(DB, tmp.name)
    conn = sqlite3.connect(tmp.name)
    try:
        conn.executescript(sql)
        conn.commit()
        counts = {
            t: conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
            for t in ("students", "scores", "scholarships")
        }
        tail = conn.execute("SELECT * FROM students ORDER BY id DESC LIMIT 2").fetchall()
        return counts, tail
    finally:
        conn.close()
        Path(tmp.name).unlink(missing_ok=True)


def main():
    for key, sql in TASKS.items():
        print(f"--- {key} ---")
        if not sql.strip():
            print("  TODO：还没写")
            continue
        try:
            counts, tail = run_task(sql)
        except Exception as e:
            print("  SQL 出错：", e)
            continue
        print(
            f"  students {counts['students']} 行 / scores {counts['scores']} 行 / scholarships {counts['scholarships']} 行"
        )
        print("  最后两名学生：", tail)


if __name__ == "__main__":
    main()

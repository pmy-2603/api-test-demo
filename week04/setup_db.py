"""生成 W4D1 用的练习数据库 week04/school.db。

已经帮你跑过一次了；如果库被改乱了，重新运行：
    py week04/setup_db.py
"""
import sqlite3
from pathlib import Path

DB = Path(__file__).with_name("school.db")

STUDENTS = [
    (1, "张三", "男", "一班", 18, "大连"),
    (2, "李四", "女", "一班", 19, "大连"),
    (3, "王五", "男", "二班", 18, "沈阳"),
    (4, "赵六", "女", "二班", 20, "大连"),
    (5, "孙七", "男", "一班", 19, "鞍山"),
    (6, "周八", "女", "三班", 18, "大连"),
    (7, "吴九", "男", "三班", 21, "沈阳"),
    (8, "郑十", "女", "一班", 18, "大连"),
    (9, "冯一", "男", "二班", 19, "鞍山"),
    (10, "陈二", "女", "三班", 18, "沈阳"),
    (11, "褚三", "男", "一班", 20, "大连"),
    (12, "卫四", "女", "二班", 18, "大连"),
]

SCORES_TEXT = """
1 语文 88
1 数学 92
1 英语 75
2 语文 85
2 数学 90
2 英语 80
3 语文 70
3 数学 65
3 英语 60
4 语文 92
4 数学 88
4 英语 85
5 语文 78
5 数学 82
5 英语 71
6 语文 60
6 数学 58
6 英语 66
7 语文 95
7 数学 97
7 英语 90
8 语文 74
8 数学 70
8 英语 68
9 语文 81
9 数学 76
9 英语 79
10 语文 66
10 数学 72
10 英语 63
11 语文 89
11 数学 84
11 英语 87
12 语文 77
12 数学 80
12 英语 73
"""


def main():
    if DB.exists():
        DB.unlink()
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            gender TEXT,
            class_name TEXT,
            age INTEGER,
            city TEXT
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            subject TEXT,
            score INTEGER,
            exam_date TEXT DEFAULT '2026-12-20'
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE scholarships (
            student_id INTEGER,
            level TEXT,
            amount INTEGER
        )
        """
    )
    cur.executemany(
        "INSERT INTO scholarships VALUES (?, ?, ?)",
        [(1, "一等", 3000), (4, "二等", 2000), (7, "一等", 3000)],
    )
    cur.executemany("INSERT INTO students VALUES (?, ?, ?, ?, ?, ?)", STUDENTS)
    score_rows = []
    for line in SCORES_TEXT.strip().splitlines():
        sid, subject, score = line.split()
        score_rows.append((int(sid), subject, int(score)))
    cur.executemany(
        "INSERT INTO scores (student_id, subject, score) VALUES (?, ?, ?)", score_rows
    )
    conn.commit()
    conn.close()
    print(f"已生成 {DB}：students {len(STUDENTS)} 行，scores {len(score_rows)} 行")


if __name__ == "__main__":
    main()

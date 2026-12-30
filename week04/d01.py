"""W4D1 SQL 入门：单表查询 10 题。

做法：
1. 看 week04/D1-SQL入门.md 的语法说明；
2. 把每条 SQL 写到 QUERIES 对应的空字符串里（一条写一句，不要写分号也行）；
3. 运行 py week04/d01.py 看每条的结果长什么样；
4. 运行 py week04/check_d01.py 验收，目标 10/10 全 PASS。

注意：字符串用单引号，例如 '一班'；列名、表名不要加引号。
"""

import sqlite3
from pathlib import Path

DB = Path(__file__).with_name("school.db")

QUERIES = {
    "q1": "select name,age from students ",  # 查询所有学生的姓名和年龄（只显示 name、age 两列）
    "q2": "select * from students where class_name = '一班'",  # 查询一班的所有学生（显示全部列：id, name, gender, class_name, age, city）
    "q3": "select name,age from students where age >= 19",  # 查询年龄大于等于 19 的学生，显示姓名和年龄
    "q4": "select name,class_name,city from students where city = '大连' and gender = '女'",  # 查询大连的女生，显示姓名、班级、城市
    "q5": "select name,age from students where age between 19 and 20",  # 查询年龄在 19 到 20 之间（含 19 和 20）的学生，显示姓名、年龄
    "q6": "select name,class_name from students where class_name  not in ('一班','二班')",  # 查询不是一班也不是二班的学生，显示姓名、班级
    "q7": "select name from students where name like '%三'",  # 查询名字最后一个字是“三”的学生，显示姓名
    "q8": "select id,name,age from students order by age desc,id asc ",  # 所有学生按年龄从大到小排序，年龄相同按 id 从小到大；显示 id、姓名、年龄
    "q9": "select name,age from students order by age desc limit 3",  # 查询年龄最大的 3 名学生，显示姓名、年龄（从大到小）
    "q10": "select name,age,city from students where city = '大连' and age between 18 and 19 order by age limit 2 ",  # 年龄在 18 到 19 岁之间、城市是大连的学生，按年龄从小到大，只取前 2 条；显示姓名、年龄、城市
}


def run(sql):
    conn = sqlite3.connect(DB)
    try:
        return conn.execute(sql).fetchall()
    finally:
        conn.close()


def main():
    for key, sql in QUERIES.items():
        print(f"--- {key} ---")
        if not sql.strip():
            print("  TODO：还没写")
            continue
        try:
            rows = run(sql)
        except Exception as e:
            print("  SQL 出错：", e)
            continue
        for row in rows:
            print(" ", row)


if __name__ == "__main__":
    main()

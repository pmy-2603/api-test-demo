"""W4D3 SQL 多表查询（JOIN）：10 题。

做法：
1. 看 week04/D3-多表查询JOIN.md；
2. 把每条 SQL 填到 QUERIES 对应的空字符串里；
3. 运行 py week04/d03.py 看结果；
4. 运行 py week04/check_d03.py 验收，目标 10/10 全 PASS。

表：
  students(id, name, gender, class_name, age, city)     12 行
  scores(id, student_id, subject, score, exam_date)     36 行
  scholarships(student_id, level, amount)               3 行（1 号一等、4 号二等、7 号一等）
"""

import sqlite3
from pathlib import Path

DB = Path(__file__).with_name("school.db")

QUERIES = {
    "q1": "",  # 每个学生的姓名和总分，显示 name、总分；按总分从高到低，总分相同按学号升序
    "q2": "",  # 每个学生的姓名和语文成绩，显示 name、score；按分数从高到低，分数相同按学号升序
    "q3": "",  # 每个班的英语平均分（保留 1 位小数），显示 class_name、平均分；按平均分从高到低
    "q4": "",  # 大连学生的姓名和所学科目成绩，显示 name、subject、score；按学号升序，学号相同按科目名升序
    "q5": "",  # 每个学生的姓名、总分、平均分（保留 1 位小数），显示 name、总分、平均分；按平均分从高到低，平均分相同按学号升序
    "q6": "",  # 有奖学金的学生姓名和奖学金等级，显示 name、level；按学号升序
    "q7": "",  # 所有学生的姓名和奖学金等级，没有奖学金的也要显示（等级为 NULL）；按学号升序
    "q8": "",  # 统计每种奖学金等级的人数，显示 level、人数
    "q9": "",  # 没有奖学金的学生姓名（只显示 name，一行一列）；按学号升序
    "q10": "",  # 总分高于 250 的学生姓名和总分，显示 name、总分；按总分从高到低，总分相同按学号升序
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

"""W4D2 SQL 聚合与分组：10 题。

做法：
1. 看 week04/D2-聚合与分组.md；
2. 把每条 SQL 填到 QUERIES 对应的空字符串里；
3. 运行 py week04/d02.py 看结果；
4. 运行 py week04/check_d02.py 验收，目标 10/10 全 PASS。

表：students(id, name, gender, class_name, age, city) 12 行
    scores(id, student_id, subject, score, exam_date) 36 行
"""

import sqlite3
from pathlib import Path

DB = Path(__file__).with_name("school.db")

QUERIES = {
    "q1": "select count(*) from scores",  # 统计 scores 表一共有多少条成绩记录（只返回 1 行 1 列）
    "q2": "select max(score),min(score) from scores where subject = '语文'",  # 统计语文成绩的最高分和最低分（1 行 2 列：最高分在前、最低分在后）
    "q3": "select subject,count(exam_date) from scores group by subject",  # 按科目统计各有多少条成绩记录，显示科目、条数
    "q4": "select student_id,sum(score) from scores group by student_id order by sum(score) desc,student_id",  # 统计每个学生的总分，显示 student_id、总分；按总分从高到低，总分相同按 student_id 从小到大
    "q5": "select subject,round(avg(score),1) from scores group by subject having avg(score) >= 75",  # 按科目统计平均分，只保留平均分 >= 75 的科目；显示科目、平均分（保留 1 位小数）
    "q6": "select class_name,count(*) from students group by class_name",  # 统计每个班的学生人数，显示班级、人数
    "q7": "select subject,max(score) from scores group by subject",  # 统计每个科目的最高分，显示科目、最高分
    "q8": "select student_id,round(avg(score),1) from scores group by student_id having avg(score) > 85 order by avg(score) desc",  # 统计每个学生的平均分（保留 1 位小数），只保留平均分 > 85 的学生；显示 student_id、平均分，按平均分从高到低
    "q9": "select city,count(*) from students group by city order by count(*) desc,city",  # 统计每个城市的学生人数，显示城市、人数；按人数从多到少，人数相同按城市名升序
    "q10": "select subject,count(*),round(avg(score),1) from scores where score >= 85 group by subject",  # 只统计 score >= 85 的成绩，按科目统计条数和平均分（平均分保留 1 位小数）；显示科目、条数、平均分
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

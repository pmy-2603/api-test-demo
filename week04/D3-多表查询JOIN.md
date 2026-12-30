# 第 4 周 · D3：多表查询 JOIN

> 今天约 2 小时：看卡 25 分钟 → 写 `week04/d03.py` 60 分钟 → `check_d03.py` 改到全过 → 记笔记。
> 库还是 `week04/school.db`，今天多了一张表：**scholarships**（3 行，见 `setup_db.py`）。

## 1. 为什么需要 JOIN

两张表是分开存的：

- `students`：id、name、gender、class_name、age、city
- `scores`：student_id、subject、score —— **只有学号，没有姓名**

现在要“每个学生的姓名和总分”：姓名在 `students`，分数在 `scores`，两边靠 `students.id = scores.student_id` 对上。这种把两张表按某个共同列拼在一起的查询，就是 JOIN。

## 2. INNER JOIN（最常用）：两边能对上的才留下

```sql
SELECT s.name, sc.score
FROM students s
JOIN scores sc ON s.id = sc.student_id
WHERE sc.subject = '语文';
```

逐行拆：

- `FROM students s`：`s` 是给 `students` 起的**别名**，后面写 `s.name` 代替 `students.name`；`scores sc` 同理。
- `JOIN scores sc ON s.id = sc.student_id`：把两张表按“学生表的 id = 成绩表的 student_id”拼起来；`JOIN` 不写 `INNER` 也是内连接。
- **两个表都有 `id` 列**，写 `id` 会报 `ambiguous column name: id`，所以带表名/别名：`s.id`、`sc.student_id`。
- JOIN 之后照样可以 `WHERE`、`GROUP BY`、`HAVING`、`ORDER BY`，前面学的都能用。

## 3. LEFT JOIN：左表全留，右表没有的填 NULL

```sql
SELECT s.name, sc.level
FROM students s
LEFT JOIN scholarships sc ON s.id = sc.student_id;
```

- 左表是 `students`（写在 `LEFT JOIN` 前面的那张），12 个学生**全保留**；
- 右表 `scholarships` 只有 3 个人有奖学金，其余 9 人对应的 `sc.level` 是 `NULL`（Python 里读出来是 `None`）。
- 想筛“没有奖学金的学生”：`WHERE sc.level IS NULL`。注意 **NULL 要用 `IS NULL` 判断，写 `= NULL` 永远不成立**。
- 连接条件写在 `ON` 里：写到 `WHERE` 里会把左表中没配上的行也过滤掉，等于变成内连接。

`INNER JOIN` vs `LEFT JOIN`：前者只要两边都有配对的，后者要左边全部、右边缺的补 NULL。

## 4. JOIN + 聚合：按人/按班统计

“每个学生的总分”= 先把成绩拼到学生上，再按学生分组：

```sql
SELECT s.name, SUM(sc.score)
FROM students s
JOIN scores sc ON s.id = sc.student_id
GROUP BY s.id, s.name;
```

想分组后筛（如总分超过 250）用 `HAVING SUM(sc.score) > 250`；要稳住并列的顺序，`ORDER BY SUM(sc.score) DESC, s.id ASC`。

## 5. 今天要做的

打开 `week04/d03.py`，`QUERIES` 里 `q1`–`q10` 注释就是需求。表结构：

- `students`：id, name, gender, class_name, age, city（12 行）
- `scores`：id, student_id, subject, score, exam_date（36 行，每人语文/数学/英语 3 条）
- `scholarships`：student_id, level, amount（3 行：1 号一等、4 号二等、7 号一等）

```bash
py week04/d03.py          # 看结果
py week04/check_d03.py    # 验收，目标 10/10 全 PASS
```

可能踩的坑：

- `ambiguous column name: id`：`id` 前面加别名 `s.id`。
- 少写 `ON`：会报错或返回笛卡尔积（12×36=432 行）。
- `WHERE sc.level = NULL` 查不出空值，要写 `IS NULL`。
- 别名在 `ON` 里用 `s.id`，`SELECT` 里用 `s.name`，别一个带一个不带。
- 有 `ORDER BY` 的题顺序要对；科目名按数据库默认排序：数学 → 英语 → 语文。

## 6. 参考视频（可选）

黑马 **BV1Kr4y1i7ru**：P37 多表关系介绍、P38 多表查询概述、P39 内连接、P40 外连接（各约 10 分钟），重点看 P38、P39、P40。P37 可以跳过，今天不考理论。

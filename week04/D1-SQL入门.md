# 第 4 周 · D1：SQL 入门 —— 单表查询

> 今天约 2 小时：看卡 20 分钟 → 写 `week04/d01.py` 60 分钟 → 跑 `check_d01.py` 改到全过 → 记 10 分钟笔记。
> 不用装任何软件：Python 自带 `sqlite3`，练习库已经生成好了：`week04/school.db`。

## 1. 测试为什么必须会 SQL

三个每天都会碰到的场景：

1. **验数据**：调了“新增学生”接口返回 200，但数据库里到底有没有这条？前端显示的名字对不对，要看库里存的是什么。
2. **造数据 / 清数据**：测“学生列表分页”需要 50 条数据，不能靠手点 50 次。
3. **定位 bug**：页面显示分数不对，是接口算错了，还是库里本来就错？查一下就分清是谁的锅。

招聘要求里“熟悉 SQL”不是加分项，是必需项，所以第 4 周先把查询写顺。

## 2. 库长什么样

`week04/school.db` 里两张表（`py week04/setup_db.py` 可重新生成）：

**students**（12 行）

| 列名 | 含义 | 例子 |
|---|---|---|
| id | 学号，主键 | 1 |
| name | 姓名 | 张三 |
| gender | 性别 | 男 / 女 |
| class_name | 班级 | 一班 / 二班 / 三班 |
| age | 年龄 | 18 |
| city | 城市 | 大连 / 沈阳 / 鞍山 |

**scores**（36 行 = 12 人 × 3 科）：`student_id`、`subject`（语文/数学/英语）、`score`、`exam_date`

今天只用 `students` 一张表，`scores` 留给 D2。

## 3. 一条查询的骨架

```sql
SELECT 要看的列 FROM 表 WHERE 条件 ORDER BY 排序列 LIMIT 条数;
```

- `SELECT name, age` 只看两列；`SELECT *` 看全部列
- `FROM students` 从哪张表查
- `WHERE` 筛出满足条件的**行**（可以不写 = 全要）
- `ORDER BY` 排序（可以不写）
- `LIMIT 3` 只要前 3 条（可以不写）

**在 Python 里怎么跑**：`d01.py` 里已经写好了 `run(sql)`，你只负责把 SQL 字符串填进 `QUERIES` 对应键里，然后 `py week04/d01.py` 看结果。

**执行顺序**（初学时很容易混）：先 `FROM` 找表 → `WHERE` 筛行 → `SELECT` 选列 → `ORDER BY` 排序 → `LIMIT` 截断。

## 4. 今天要用的语法

| 想做的事 | 写法 | 例子（**不是**今日题目） |
|---|---|---|
| 看某几列 | 列名用逗号隔开 | `SELECT name, city FROM students` |
| 相等 / 不等 | `=` / `<>`（或 `!=`） | `WHERE id = 1`、`WHERE city <> '沈阳'` |
| 大于等于 | `>=`、`>`、`<=`、`<` | `WHERE age > 18` |
| 同时满足多个条件 | `AND` | `WHERE city = '沈阳' AND gender = '男'` |
| 满足任意一个 | `OR`（优先级低于 AND，混用加括号） | `WHERE id = 1 OR id = 2` |
| 在一个范围里 | `BETWEEN a AND b`（含 a 和 b） | `WHERE age BETWEEN 18 AND 20` |
| 在某个集合里 | `IN ('一班', '三班')`；否定 `NOT IN (...)` | `WHERE class_name IN ('一班', '三班')` |
| 模糊匹配 | `LIKE`，`%` 代表任意多个字符，`_` 代表一个字符 | `WHERE name LIKE '张%'`（姓张的） |
| 排序 | `ORDER BY 列 方向`，默认 `ASC` 升序，`DESC` 降序 | `ORDER BY age DESC, id ASC` |
| 看前几条 | `LIMIT 数字` | `LIMIT 2` |

三个必守的细节：

1. **字符串用单引号**：`'一班'`；数字不加引号：`18`。
2. **判断相等写一个等号** `=`，写成 `==` 会直接报错。
3. SQL 关键字大小写无所谓，习惯写大写；表名、列名写小写。

## 5. 今天要做的

打开 `week04/d01.py`，`QUERIES` 里 `q1` 到 `q10` 每条注释就是需求，把 SQL 填进对应空字符串：

```bash
py week04/d01.py          # 看每条查询返回什么，和需求对照
py week04/check_d01.py    # 验收，目标：10/10 全 PASS
```

`q1`–`q7` 只看返回哪些行、哪些列，不要求顺序；`q8`–`q10` 有排序/截断，顺序也必须对。

卡住了先自己看结果：`ERROR` 一般是列名拼错、少了引号或关键字拼错（如 `WHER`、`ORDER BY` 写反）；结果全空先检查条件值写没写错字。

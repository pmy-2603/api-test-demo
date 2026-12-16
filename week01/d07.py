# 第 6 天练习：文件读写（W1 最关键的一天，明天的 analyze.py 全靠今天）
#
# 你的播放列表里没有这一节（「拓展」6 集被剪掉了），改看自学卡：
#   week01/D6-文件读写-自学卡.md      ← 15 分钟看完再来做这里
#
# 运行：py week01/d07.py      ← 必须在项目根目录跑（Terminal，不是绿色三角）
#       因为文件路径写的是 data/students.csv，相对"当前所在目录"
#       按绿色三角跑会报 FileNotFoundError：路径没错，是工作目录错了
#
# 做完每一题对照"核对点"自己看一眼，5 题全对再往下走。
from pydoc import stripid

# data/students.csv 长这样（共 13 行，第 1 行是表头，刘洋那行英语是空的）：
#   学号,姓名,班级,语文,数学,英语
#   2023010101,张伟,计科2301,88,92,79
#   ...
#   2023010104,刘洋,计科2301,81,90,
#   ...


# ---- 练习 1 · with + 文件读取（文件读取、with）----------------------
# 要求：用 with open(...) 打开 data/students.csv，把每一行打印出来
#       正好 13 行，第一行是：学号,姓名,班级,语文,数学,英语
# 提示：with open("data/students.csv", "r", encoding="utf-8") as f:
#           for line in f:
#               print(line)
#       注意 line 末尾自带你换行符，print 又会加一个 → 会多出空行
#       想紧凑就 print(line.strip()) 或 print(line, end="")
# 先别管 encoding 选哪个，用 utf-8 跑出来看到 13 行就行

with open("data/students.csv", "r", encoding = "utf-8") as f:
    for line in f:
        print(line.strip())


# ---- 练习 2 · 文件编码 / BOM（文件编码那集）--------------------------
# 目标：发现这个 CSV 开头藏了一个看不见的字符
# 要求：
#   1. 用 encoding="utf-8" 打开，读第一行，打印第一行的前 12 个字符
#      再打印：repr(第一行的第一个字符)   → 你会看到 '\ufeff'
#   2. 把 encoding 改成 "utf-8-sig" 重读一次，同样打印前 12 个字符
#      → BOM 被自动去掉，开头直接是 "学号,姓名..."
# 提示：\ufeff 叫 BOM —— 用 Excel 另存的 CSV 常带这个头，肉眼看不见，
#       但如果你把表头当字典的键去取值，就会因为键是 "\ufeff学号" 而取不到
#       明天写 analyze.py 读表头时，这就是第一个坑

with open("data/students.csv", "r", encoding="utf-8") as f:
    first = f.readline()
print(first[:12])
print(repr(first[0]))

with open("data/students.csv", "r", encoding="utf-8-sig") as f:
    first = f.readline()
print(first[:12])
print(repr(first[0]))


# ---- 练习 3 · 写入文件（写入那集）-----------------------------------
# 要求：用 with open(..., "w", encoding="utf-8") 往 week01/demo_out.txt 写两行：
#           第一行内容：hello
#           第二行内容：文件写入成功
#       写完后重新打开那个文件，把内容读出来打印
# 核对点：week01/demo_out.txt 真的出现在文件夹里，重读打印出 2 行
# 提示：f.write("hello\n") —— \n 要自己写，write 不会自动换行
#       "w" 模式会清空原文件；"a" 是追加（文件操作模式那集）

with open("week01/demo_out.txt", "w", encoding = "utf-8") as f:
    f.write("hello\n")
    f.write("文件写入成功\n")
with open("week01/demo_out.txt", "r", encoding = "utf-8") as f:
    for line in f:
        print(line.strip())

# ---- 练习 4 · 拆分一行（为明天 prepare）-----------------------------
# 要求：读 data/students.csv 的**第 2 行**（第一条数据），
#       去掉末尾换行，按逗号拆开，打印：
#         拆分结果是几段：6
#         姓名：张伟
# 提示：line.strip().split(",")  → 拿到列表 ["2023010101","张伟",...]
#       数一数用 len(...)，取姓名用 [1]（列表下标从 0 数）
#       注意这里读的是"第 2 行"，不是第一条 for 循环拿到的行

with open("data/students.csv", "r", encoding = "utf-8-sig") as f:
    lines = f.readlines()
    line = lines[1]
    parts = line.strip().split(",")
    print(f"拆分结果是几段：{len(parts)}")
    print(f"姓名：{parts[1]}")


# ---- 练习 5 · 数行数 + 找出脏数据（明天 load_rows 的预告）------------
# 要求：读整个文件（跳过表头），统计并打印两行：
#         数据行数：12
#         英语为空的行：1
# 提示：先把所有行读进列表：lines = f.readlines()
#       跳过表头：for line in lines[1:]:
#       拆完字段后，英语是 parts[5]（下标：学号0 姓名1 班级2 语文3 数学4 英语5）
#       判断它是不是空字符串：if parts[5] == "":
#       注意：刘洋那行写成 ...,81,90, → 最后一个逗号后面是空的

with open("data/students.csv", "r", encoding = "utf-8-sig") as f:
    num = 0
    h = 0
    lines = f.readlines()
    for line in lines[1:]:
        h += 1
        parts = line.strip().split(",")
        if(parts[5] ==  ""):
            num += 1
    print(f"英语为空的行：{num}")
    print(f"数据行数：{h}")



# ======================================================================
# 跑通后存档：
#   git add -A
#   git commit -m "d07: 文件读写、编码、拆分 CSV 行"
# ======================================================================

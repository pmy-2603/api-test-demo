这周我学了
基础	print、变量、input()、int() 转换、type()
字符串	f-string、:.2f 保留两位小数、strip() 去首尾空白、split(",") 按逗号把一行切成一段一段、切片 [:12] / [1:]
判断	比较/逻辑运算、if / elif / else、边界 >= 与 >
循环	for ... in、while、range()、continue
容器	列表（append、len）、字典（键取值、嵌套字典、in、+=）
函数	def、参数、return、"""文档"""、__doc__
异常	try / except ValueError、失败返回 None

strip()去掉首尾的空白字符line = "2023010101,张伟,计科2301,88,92,79\n"   # 从文件读出来，末尾藏着 \n
line.strip(),就会把结尾的\n删掉
如果直接 split(",")，最后一个字段会变成 "79\n"。此时它看起来和 "79" 一样，但 Python 认为两者不同，所以用字符串比较时必然不相等
split(",")"2023010101,张伟,计科2301,88,92,79".split(",")# → ['2023010101', '张伟', '计科2301', '88', '92', '79']
[:12]从头取到第12个之前s = "2023010101,张伟,..."
s[:12]    # → '2023010101,张'   前 12 个字符（下标 0～11）
[1:]从第二个取到末尾lines = ["学号,姓名,...", "2023010101,张伟,...", "2023010102,王芳,..."]
lines[1:]   # → ['2023010101,张伟,...', '2023010102,王芳,...']
range()生成一串连续整数，让 for 循环能够按次数循环。它生成序列时遵循含开头、不含末尾的规则
range(5)          # 0, 1, 2, 3, 4             不写起点默认 0；到 5 之前停
range(1, 11)      # 1, 2, 3, ..., 10         从 1 到 10（不包含 11）
range(1, 11, 2)   # 1, 3, 5, 7, 9            第三个数是步长，每次跳 2
continue跳过本轮循环中剩下的代码，直接开始下一轮
for i in range(5):
    if i == 2:
        continue
    print(i)      # 输出 0 1 3 4（跳过 2）

for i in range(5):
    if i == 2:
        break
    print(i)      # 输出 0 1（到 2 就停）
append：往列表末尾追加一个元素
rows = []
rows.append({"姓名": "张伟", "语文": 88})
rows.append({"姓名": "王芳", "语文": 95})
# rows → [{'姓名': '张伟', '语文': 88}, {'姓名': '王芳', '语文': 95}]

文件和编码
with open(路径, "r"/"w", encoding="utf-8-sig") as f:   # "r" 读 / "w" 写（覆盖），路径可以是相对或绝对
utf-8 读出的第一个字符是 \ufeff，用 repr() 才能看见 → 改用 utf-8-sig
写文件要自己拼 , 和 \n；写 Excel 能打开的中文用 utf-8-sig

FileNotFoundError 十有八九是目录错了
读报错：KeyError（键不存在）、NameError（变量不存在/不在作用域）
IndexError（下标越界）、IndentationError（缩进）

load_rows(path)	读 CSV，跳过英语为空的行 → 返回 11 个字典 + 跳过数 1
calc(rows)	每班人数、三科总分 → 算均分；再遍历一次找总分最高的人（赵敏 278）
save(stats, path)	sorted(stats) 按班级升序，写 data/summary.csv
main()	串起来，打印三行摘要

readline 和 readlines 区别
f.readline()	一行	一个字符串（末尾带 \n）
f.readlines()	剩下的全部	列表，每项是一行（也带 \n）
补充：readline() 每调用一次，文件读取位置就向下移动一行，因此连续调用两次会读到两行
for c in sorted(stats)
sorted(stats)：取出 stats 的所有键（三个班级名），按升序排好 → ['计科2301', '计科2302', '软件2301']
for c in ...：依次把班级名装进 c，每个班跑一轮
stats 的结构：
stats              外层字典：键 = 班级，值 = 小字典
  └─ "计科2301"     内层字典：键 = 人数 / 语文 / 数学 / 英语
       ├─ "人数": 3
       ├─ "语文": 255    （总分，不是均分）
       ├─ "数学": 244
       └─ "英语": 250
均分没有存进字典，是打印/写文件时现算：d["语文"] / d["人数"]，再用 :.2f 保留两位

try / except ValueError 的固定格式如下：
try:
    # 1. 可能出错的代码（只放这一小段）
    num = int(input("请输入一个整数："))
except ValueError:
    # 2. 出错时执行的补救代码
    print("你输入的不是整数")
try: 和 except ValueError: 各自占一行，且行尾都要有冒号，两者都必须缩进 4 个空格
except 后面必须写明要捕获的异常类型。ValueError 专门处理“值的格式不正确”这一类错误，比如 int("abc")；NameError、ZeroDivisionError、FileNotFoundError 等异常它不会接住。
只有放进 try: 的代码才会受到保护。不要为了省事，把整个程序都放进 try 里。
在 try 里定义、且在出错后仍要使用的变量，必须提前赋一个默认值。否则报错跳到 except 时，这个变量根本不存在（你在 d06 里已经遇到过 num 在 except 中不可用的情况）。
不要写不指定异常类型的 except:。它会吞掉所有错误，包括你自己代码写错时产生的 NameError，导致问题更难排查。
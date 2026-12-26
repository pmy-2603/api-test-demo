# 学习笔记

> 按主题整理，内容只调了顺序和排版，没有删东西。

---

## 第 1 周 · Python 基础

### 一、这周学了什么

| 模块 | 内容 |
|---|---|
| 基础 | `print`、变量、`input()`、`int()` 转换、`type()` |
| 字符串 | f-string、`:.2f` 保留两位小数、`strip()` 去首尾空白、`split(",")` 按逗号把一行切成一段一段、切片 `[:12]` / `[1:]` |
| 判断 | 比较/逻辑运算、`if / elif / else`、边界 `>=` 与 `>` |
| 循环 | `for ... in`、`while`、`range()`、`continue` |
| 容器 | 列表（`append`、`len`）、字典（键取值、嵌套字典、`in`、`+=`） |
| 函数 | `def`、参数、`return`、`"""文档"""`、`__doc__` |
| 异常 | `try / except ValueError`、失败返回 `None` |

---

### 二、字符串常用操作

#### strip() 去掉首尾空白

```python
line = "2023010101,张伟,计科2301,88,92,79\n"   # 从文件读出来，末尾藏着 \n
line.strip()   # 就会把结尾的 \n 删掉
```

如果直接 `split(",")`，最后一个字段会变成 `"79\n"`。此时它看起来和 `"79"` 一样，但 Python 认为两者不同，所以用字符串比较时必然不相等。

#### split(",") 按逗号拆开

```python
"2023010101,张伟,计科2301,88,92,79".split(",")
# → ['2023010101', '张伟', '计科2301', '88', '92', '79']
```

#### 切片 [:12] 和 [1:]

```python
s = "2023010101,张伟,..."
s[:12]    # → '2023010101,张'   从头取到第 12 个之前（下标 0～11）
```

```python
lines = ["学号,姓名,...", "2023010101,张伟,...", "2023010102,王芳,..."]
lines[1:]   # → ['2023010101,张伟,...', '2023010102,王芳,...']   从第二个取到末尾
```

---

### 三、循环与 range()

`range()` 生成一串连续整数，让 `for` 循环能够按次数循环。它生成序列时遵循“含开头、不含末尾”的规则。

```python
range(5)          # 0, 1, 2, 3, 4             不写起点默认 0；到 5 之前停
range(1, 11)      # 1, 2, 3, ..., 10          从 1 到 10（不包含 11）
range(1, 11, 2)   # 1, 3, 5, 7, 9             第三个数是步长，每次跳 2
```

#### continue 和 break

```python
for i in range(5):
    if i == 2:
        continue
    print(i)      # 输出 0 1 3 4（跳过 2）

for i in range(5):
    if i == 2:
        break
    print(i)      # 输出 0 1（到 2 就停）
```

- `continue`：跳过本轮循环中剩下的代码，直接开始下一轮
- `break`：直接结束整个循环

---

### 四、列表 append

往列表末尾追加一个元素：

```python
rows = []
rows.append({"姓名": "张伟", "语文": 88})
rows.append({"姓名": "王芳", "语文": 95})
# rows → [{'姓名': '张伟', '语文': 88}, {'姓名': '王芳', '语文': 95}]
```

---

### 五、文件读写与编码

```python
with open(路径, "r"/"w", encoding="utf-8-sig") as f:   # "r" 读 / "w" 写（覆盖），路径可以是相对或绝对
```

- `utf-8` 读出的第一个字符是 `\ufeff`，用 `repr()` 才能看见 → 改用 `utf-8-sig`
- 写文件要自己拼 `,` 和 `\n`；写 Excel 能打开的中文用 `utf-8-sig`
- `FileNotFoundError` 十有八九是目录错了

读写文件的两种读法：

| 方法 | 读什么 | 返回什么 |
|---|---|---|
| `f.readline()` | 一行 | 一个字符串（末尾带 `\n`） |
| `f.readlines()` | 剩下的全部 | 列表，每项是一行（也带 `\n`） |

补充：`readline()` 每调用一次，文件读取位置就向下移动一行，因此连续调用两次会读到两行。

常见报错对照：

- `KeyError`：键不存在
- `NameError`：变量不存在 / 不在作用域
- `IndexError`：下标越界
- `IndentationError`：缩进错误

---

### 六、第 1 周大作业：analyze.py

| 函数 | 作用 |
|---|---|
| `load_rows(path)` | 读 CSV，跳过英语为空的行 → 返回 11 个字典 + 跳过数 1 |
| `calc(rows)` | 每班人数、三科总分 → 算均分；再遍历一次找总分最高的人（赵敏 278） |
| `save(stats, path)` | `sorted(stats)` 按班级升序，写 `data/summary.csv` |
| `main()` | 串起来，打印三行摘要 |

#### stats 的结构

```text
stats              外层字典：键 = 班级，值 = 小字典
  └─ "计科2301"     内层字典：键 = 人数 / 语文 / 数学 / 英语
       ├─ "人数": 3
       ├─ "语文": 255    （总分，不是均分）
       ├─ "数学": 244
       └─ "英语": 250
```

均分没有存进字典，是打印/写文件时现算：`d["语文"] / d["人数"]`，再用 `:.2f` 保留两位。

#### sorted(stats) 和 for c in

```python
for c in sorted(stats)
```

- `sorted(stats)`：取出 `stats` 的所有键（三个班级名），按升序排好 → `['计科2301', '计科2302', '软件2301']`
- `for c in ...`：依次把班级名装进 `c`，每个班跑一轮

---

### 七、try / except ValueError 固定格式

```python
try:
    # 1. 可能出错的代码（只放这一小段）
    num = int(input("请输入一个整数："))
except ValueError:
    # 2. 出错时执行的补救代码
    print("你输入的不是整数")
```

- `try:` 和 `except ValueError:` 各自占一行，且行尾都要有冒号，两者都必须缩进 4 个空格
- `except` 后面必须写明要捕获的异常类型。`ValueError` 专门处理“值的格式不正确”这一类错误，比如 `int("abc")`；`NameError`、`ZeroDivisionError`、`FileNotFoundError` 等异常它不会接住
- 只有放进 `try:` 的代码才会受到保护。不要为了省事，把整个程序都放进 `try` 里
- 在 `try` 里定义、且在出错后仍要使用的变量，必须提前赋一个默认值。否则报错跳到 `except` 时，这个变量根本不存在（d06 里已经遇到过 `num` 在 `except` 中不可用的情况）
- 不要写不指定异常类型的 `except:`。它会吞掉所有错误，包括你自己代码写错时产生的 `NameError`，导致问题更难排查

---

## 第 2 周 · 接口测试入门（requests）

### 一、requests.get 返回的 r 是什么

`r = requests.get("...")` 返回的 `r`：

可以理解为：程序版的“在浏览器中输入地址按回车”。在浏览器中得到的是一个网页，在程序里返回的是一个结果（响应对象），里面保存着服务器返回的全部内容。

`r` 上最常用的三样：

| 写法 | 得到什么 | 类型 |
|---|---|---|
| `r.status_code` | 状态码 200 | 数字（int） |
| `r.text` | 服务器返回的原始文本 | 字符串（str） |
| `r.json()` | 把上面那段文本解析后得到的字典 | 字典（dict） |

补充：`r.status_code` 中的 `.` 表示“从 r 中取出 status_code 这一项”。

### 二、为什么用 r.json() 而不是 json.loads()

- `r.json()` 内部执行的就是 `json.loads()`，它替你完成这一步。
- `r.json()` 的括号里不需要填内容，因为要解析的数据已经保存在 `r` 自己里面，解析的就是 `r` 里的内容。
- `json.loads()` 是独立的函数，括号里要写东西。

```python
data = r.json()                 # 括号空着：解析 r 自己的响应体
data = json.loads(r.text)       # 括号有东西：因为得把字符串递进去
```

关于 `r.text`：

`r.text` 是字符串：`'{"login": "pmy-2603", "public_repos": 1}'`。它表面像字典，实际是普通字符串。要用 `r.json()` 解析成字典。

### 三、data["login"] 和 assert

- `data` 现在是字典，`data["login"]` 表示取出字典中键 `"login"` 对应的值，也就是 `"pmy-2603"`。
- `assert r.status_code == 200` 可理解为：“我断言状态码是 200，如果不是就报错。”
- `assert` 和 `if` 的区别：`if` 不成立是正常分支，`assert` 不成立会抛 `AssertionError` 并停止。
- d01 踩的三个坑：URL 忘了加引号、`r404` 存成了网址字符串、`print` 格式漏了文字。

### 四、params / headers / json=（d02）

| 参数 | 作用 | 发送时去了哪 | httpbin 回显在哪 |
|---|---|---|---|
| `params={...}` | 把参数拼到 URL 查询串上，如 `?name=pmy&page=2` | URL 后面 | `data["args"]`，值都变成字符串 |
| `headers={...}` | 加请求头，如 `{"X-Test": "pmy"}` | 请求头 | `data["headers"]["X-Test"]` |
| `json={...}` | 字典转成 JSON 字符串放进请求体，并自动加 `Content-Type: application/json` | 请求体 | `pdata["json"]`，数字仍是数字 |

- `json=` 和 `data=` 不一样：`data={...}` 发出去的是表单（`name=pmy&score=88`），httpbin 回显在 `form` 里，`json` 是 `None`。
- 字典套字典：`data["args"]["name"]` 是先拿到 `args` 那层小字典，再取里面的 `name`。
- `data` / `pdata` 是**自己起的变量名**，不是 httpbin 的字段；httpbin 回显里也有一个 `data` 键，存的是原始请求体字符串。
- 为什么要分层：把提交的内容放在 `json` / `form` 里，避免和 httpbin 自己的 `url`、`headers` 这些回显字段重名、互相覆盖。
- 用例里要同时断言状态码和返回内容，比如 `assert pdata["json"]["score"] == 88`；404 用例要断言 `r404.status_code == 404`。

### 五、用 json= 时 requests 内部做了什么

以 `requests.post("https://httpbin.org/post", json={"name": "pmy", "score": 88})` 为例：

`json=` 这个参数名表示：传入的字典会**先被转成 JSON 字符串**，并**自动加上请求头** `Content-Type: application/json`。上面这一行等价于手写：

```python
import json

body = json.dumps({"name": "pmy", "score": 88})
# body 变成字符串：'{"name": "pmy", "score": 88}'

requests.post(
    "https://httpbin.org/post",
    data=body,                                      # 请求体：手动传字符串
    headers={"Content-Type": "application/json"},   # 手动说明“这是 JSON”
)
```

### 六、用例设计与 assert（d03）

- 用例要素：编号 / 标题 / 请求 / 预期状态码 / 预期响应内容
- 等价类两条规则：有效等价类可合并，无效等价类**每条只错一个条件**
- `requests.get(url, auth=("用户名", "密码"))`；401 响应体是空的，不要调用 `.json()`
- `assert r.status_code == 200`：`r.status_code` 是真实的（服务器返回的，不能改）；`200` 是你断言的预期；真实的和你写的一样就通过，不一样就报错

`auth=("pmy", "wrong")` 的每一部分：

`pmy` 是提交的用户名，`wrong` 是提交的密码。这里有两份凭证：

```python
requests.get("https://httpbin.org/basic-auth/pmy/123456", auth=("pmy", "wrong"))
#               └────────── 服务器存的正确凭证 ──────────┘       └─ 你提交的 ─┘
```

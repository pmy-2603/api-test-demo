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

### 七、d04 / d05 补充要点

- 类型要分清：`params={"page": 2}` 回显为字符串 `"2"`；`json={"score": 88}` 回显为数字 `88`；空 Cookie 是 `{}`，不是空串 `''`。
- 响应头 vs 请求头：`r.headers` 是服务器返回的响应头；请求头是你发过去的，只会回显在 `r.json()["headers"]`；token 值在响应体 `data["token"]`。
- HTTP 无状态、Cookie、Session：服务器不记“上一个请求是谁”，靠客户端每次带上凭证（纸条）；Cookie 是服务器发的纸条，浏览器和 Session 自动存、自动带；`requests.get` 不带纸条；不是以后都用 Session，有登录态依赖时才用；现在 API 多用 Token（放 Authorization 头），Cookie 其实也是一个请求头，本质一样。
- 函数式用例（d05）：一条用例 = 一个 `test_` 开头的函数，里面只写“请求 + assert”，不写 print、不写 try/except；runner 逐条调用，一条失败不影响后面的用例。

---

## 第 2 周复盘（12/24–12/26）

### 一、这一周做了什么

| 日期 | 内容 | 文件 | 结果 |
|---|---|---|---|
| 12/24 | W2D1 接口入门 + requests GET + assert | `week02/d01.py` | ✅ 5 行输出全 PASS |
| 12/25 | W2D2 params / headers / POST `json=` | `week02/d02.py` | ✅ 7 行输出全 PASS |
| 12/26 | W2D3 接口用例设计：等价类 + 正常/异常用例 | `week02/d03.py` | ✅ 7 行输出全 PASS |
| 12/26 | W2D4 Bearer Token + Cookie / Session | `week02/d04.py` | ✅ 6 行输出全 PASS |
| 12/26 | W2D5 综合 5 条用例：函数式小套件 | `week02/d05.py` | ✅ 6 行输出全 PASS |

### 二、最常犯的 5 类问题

| 类型 | 具体表现 | 记住的方法 |
|---|---|---|
| ① 输出格式差一点 | d02 缺前缀、d04 多调试 `print`、`POST 状态码： 200` 多空格、“用 力”打错、漏全角冒号 | 每行都是“固定文字 + 变量”；运行前逐字核对；调试 `print` 用完删 |
| ② 类型搞错 | `params` 的 `"2"` 写成 `2`；`json` 的 `88` 写成 `"88"`；空 Cookie 写成 `''` | params 的值一律变字符串；json 保留原类型；空字典是 `{}` 不是空串 |
| ③ 字典层级找错 | `r2.json()['name']` 漏了中间的 `json`；`data['authorization']` 拼错，应为 `authenticated` | 取值前先 `print(r.json())` 看结构；`args` / `headers` / `json` 都在里层 |
| ④ 请求头 vs 响应头 | `r1.headers['Authorization']` 取 token；以为 `r.json()["headers"]` 是响应头 | `r.headers` 是响应头；请求头回显在 `r.json()["headers"]`；token 值在响应体 `data["token"]` |
| ⑤ 对象 / 变量用错 | `r404 = "https://..."` 只存了网址没发请求；`assert r.status_code == 404` 断言错对象；TC04 用成 POST | 每个请求存进响应变量，后面对这个变量断言；方法、地址照需求写 |

小问题也要记：URL 忘加引号；f-string 里双套双引号；输出里的状态码要写 `{r.status_code}` 不能写死。

### 三、反复问过的概念（复习清单）

1. `assert`：把**实际结果**和**按需求写下的预期**对比，不相等就抛 `AssertionError` 并停止。它不是“让结果按预期走”；输入对也不代表服务器一定返回 200。`if` 不成立走另一条分支，`assert` 不成立直接失败。
2. 回显 / httpbin：httpbin 是镜子，把你发的内容原样放进响应 JSON。看结构用 `print(json.dumps(r.json(), indent=2))`。`r.text` 是原始字符串，`r.json()` 是字典；断言比字典字段，不要比字符串。
3. `data["json"]["name"]` 为什么多一层：httpbin 把“你提交的内容”和“它自己的回显字段”分开存，避免你提交的 `url`、`headers` 等字段名覆盖真实回显。
4. 凭证：向服务器证明身份的东西——账号密码、验证码、Token、Cookie、API Key 都是。
5. `Bearer`：只是一个认证方式前缀，格式必须是 `Bearer `（带一个空格）+ token；少空格或写错前缀（如 `Token`）就 401。
6. Cookie / Session：Cookie 是登录后服务器发的“临时通行证”；之后每个请求在请求头里带上它；Session 会自动保存并携带，普通 `requests.get` 不会；现在的 API 多用 Token 放 `Authorization` 请求头。
7. 401 的响应体是空的，不要对它调用 `.json()`。

### 四、进入第 3 周（pytest）要盯住的

1. pytest 失败会给 `E assert 404 == 200` 这种“实际 vs 预期”对比，看到报错先找 `>` 指的那行和 `E` 那行。
2. 不用再写 `print` 和 runner，函数里只留“请求 + assert”。
3. 两个习惯继续守：类型和层级先 `print` 看清再断言；断言用响应变量，不写死值。
4. 继续守住“提示太多就废了”的教训：先自己试 10 分钟再问，带报错和行号来。

### 五、第 3 周笔记（pytest）

**运行与发现规则**

- 发现规则：文件名 `test_*.py`；函数名 `test_` 开头、且不带普通参数（参数化时由 `parametrize` 提供）。
- 运行：`py -m pytest 路径 -v`；`-v`（verbose）逐条显示用例名和结果；`-k` 按用例名筛选用例；`-s` 让 `print` 显示（pytest 默认藏 print 输出）。
- `--collect-only -q` 只列出收集到的用例、不执行，用来确认参数化生成了几条。

**W3D1 重点**

- 请求照需求写：方法、URL 照需求来，别自己换成 `head`；预期状态码/URL 写错可能“错着通过”（TC03 的教训）。
- `r.headers` 是响应头；`r.json()["headers"]` 是 httpbin 回显的请求头，两者不是一回事。
- 调试 `print` 用完删掉；函数里只留“请求 + 断言”。

**W3D2 参数化与跳过标记**

- 装饰器：写在 `def` 上一行、以 `@` 开头的语法，不改函数内部代码，只给函数加额外功能或标记；pytest 看到标记就按规则多跑或跳过。
- `@pytest.mark.parametrize("code", [200, 201, 204, 404, 500])`：一个函数用多组数据各跑一遍，生成多条用例；装饰器里的参数名必须和函数括号里的变量名一致；多个参数写进同一个字符串，如 `"name,score"`，每组数据用元组、整体用列表包好，如 `[('pmy', 88), ('lisi', 60)]`。
- 参数化之后，一个函数只写一份断言，每组数据各执行一次；不是不用写断言。
- 数据本来就是 int 时不用再 `int(code)`；作为路径一部分的值用 f-string 拼进 URL，如 `f".../status/{code}"`（漏了 `f`，`{code}` 就是普通文字）。
- `params` 是 `requests.get(url, params)` 的第二个位置参数，作用是把字典拼成 `?key=value` 查询字符串（requests 自动补 `?`、`&` 并处理编码）；查询字符串放在 `?` 后面、不属于路径，而 `/status/200` 里的 `200` 是路径，只能用 f-string 拼。
- 查询参数回显全是字符串：传 `1` 回来是 `"1"`，断言要比 `str(page)`；JSON 提交用 `json={...}`，回显在 `r.json()["json"]`，数字仍是 int。
- 字典冒号左边是键（字符串，必须加引号），右边是变量（不加引号，取变量值）：`{"name": name, "score": score}`。
- `@pytest.mark.skip(reason="本周不做 DELETE 接口")`：用例保留但跳过，报告显示 SKIPPED，函数体写 `pass` 占位。
- 用例里不写 `print`；`-k "200 or 404"` 是按生成的用例名（如 `test_tc01_status_code[200]`）筛选，不是按状态码筛选。
- W3D2 验收：`py -m pytest week03/test_d02.py -v` → 收集 12 条，`11 passed, 1 skipped`。

### 六、W3D3 fixture 前后置 + conftest.py

- fixture：用 `@pytest.fixture` 装饰的函数，给用例做**前置准备 + 后置清理**；用例把 fixture 函数名写成自己的参数，pytest 自动调用并把产出值注入这个参数（不用加括号调用）；参数名必须和 fixture 名完全一致，否则 `fixture 'xxx' not found`。fixture 里别夹带用例的请求/断言（fixture 只负责准备）。
- fixture 内部的变量（如 `s`）只在该 fixture 函数里有效；用例里拿到的是参数名（如 `logged_session`），写 `s.get(...)` 会 `NameError`。
- `yield`：把值交给用例并暂停在这行，用例结束（通过或失败）后回到 `yield` 下一行做清理；`return` 没有后置。`yield "ready"` → 调用它的用例参数 `tracked` 就等于 `"ready"`。yield 后面不要再写 `return`。
- `scope`：`function` 默认，每条用例各执行一次；`module` 每个 `.py` 文件一次；`session` 一次 pytest 命令只创建一次（首次被用到时创建，命令结束做后置；换一条命令就是新 session）。
- `conftest.py`：放公共 fixture 的约定文件，pytest 自动发现同目录及子目录的 `test_*.py`，用例里**不用 import**；只有用例参数点名它才会执行，所以不影响 d01/d02。
- `events.append(x)` 是向列表末尾追加；用 `=` 赋值会覆盖之前的记录。
- 参数化 vs fixture：参数化管“同一逻辑多组数据”，fixture 管“重复的准备 + 清理/共享资源”；两者都是装饰器、都写进用例参数，可以同时用。
- 坑：`pytest 路径 -v` 报“无法将 pytest 项识别为 cmdlet”是因为漏了 `py -m`，要写 `py -m pytest 路径 -v`。
- W3D3 验收：`py -m pytest week03/test_d03.py -v` → `5 passed`；可加 `--setup-show` 看 SETUP/TEARDOWN 顺序。

### 七、W3D4 自定义标记 + pytest.ini

- 标记（marker）是给用例贴的**分类标签**，不是变量；标签不改变用例行为，所有用例仍然存在、照常能跑，`-m` 只是在跑的时候挑一部分。
- 冒烟 smoke：核心链路几条，改完代码先跑；回归 regression：全量用例（通常是没贴标签的默认部分），发版前跑；慢用例 slow：耗时长，平时不跑、发版前再跑。今天只实际用了 smoke，regression/slow 是同一套用法，不是已经标好的“全局标记”。
- 写法：`@pytest.mark.smoke`（不传参数时不加括号）；`@pytest.mark.skip(reason="...")`、`@pytest.mark.parametrize("x", [...])` 因为要传参数才必须带括号。
- 自定义标记要先在项目根目录的 `pytest.ini` 里注册：`[pytest]` 下 `markers =` 每行一个 `名字: 说明`；不注册会警告 `Unknown pytest.mark.smoke`，加 `--strict-markers` 会直接报错（防止拼错标签名字）。`pytest.ini` 对下面的子目录全部生效，不用 import。
- 运行：`-m smoke` 只跑带 smoke 的；`-m "not smoke"` 跑其余的；`-m "smoke or slow"` 组合；参数里的 `not` / `or` 加引号。
- `-m` vs `-k`：`-k` 按用例名/参数名片段筛，临时调试用，重命名会失效、`tc01` 这种会误中别的文件；`-m` 按声明过的用途标签筛，语义稳定、一条用例可以有多个标签，适合写进 CI 长期用。
- marker 与 skip 的区别：skip 是不跑（报告显示 SKIPPED），marker 是照跑、只是可被筛出来。
- W3D4 验收：全量 `22 passed, 1 skipped`；`-m smoke` → `4 passed, 19 deselected`；`-m "not smoke"` → `18 passed, 1 skipped, 4 deselected`。

## 八、第 4 周：SQL（W4D1 单表查询）

- 测试学 SQL 的三个用途：验数据（接口报 200 后查库是否真写入）、造/清数据、定位是接口错还是库里的数据本来就错。
- 练习库 `week04/school.db`（SQLite），`students`(id, name, gender, class_name, age, city) 12 行、`scores`(student_id, subject, score, exam_date) 36 行；Python 自带 `sqlite3`，`run(sql)` 用 `conn.execute(sql).fetchall()` 拿结果。
- 查询骨架：`SELECT 列 FROM 表 WHERE 条件 ORDER BY 列 方向 LIMIT 条数`；执行顺序 FROM → WHERE → SELECT → ORDER BY → LIMIT。
- `FROM` 后面写**表名** `students`，不是文件名 `school.db`、更不是 Python 变量 `DB`（写错报 `no such table`）。
- 字符串用单引号 `'一班'`，数字不加引号；相等是 `=` 不是 `==`；`!=` / `<>` 都可以。
- `AND` 两边都要是完整条件：`where class_name != '一班' and '二班'` 里右边只是个字符串字面量，SQLite 当布尔用转成 0（假），结果永远空 `[]`；应写 `class_name not in ('一班', '二班')` 或两边都写全。
- `BETWEEN 19 AND 20` 含 19 和 20 两端；`IN (...)` 在集合里；`LIKE '%三'` 才是模糊匹配（`%` 任意多个字符，`_` 一个字符），`IS` 用于 `IS NULL`/等值，不是模糊匹配。
- 排序：`ORDER BY age DESC, id ASC`——先按 age 降序，age 相同再按 id 升序；`LIMIT 3` 在整个排序结果上截前 3 条，通常放最后。
- 两个脚本分工：`py week04/d01.py` 看每条查询返回了什么；`py week04/check_d01.py` 判对错（PASS/TODO/FAIL + 期望结果对比）。
- `.db` 是二进制文件，别在 PyCharm 里当文本打开后保存（会写坏，重跑 `py week04/setup_db.py` 恢复）。
- W4D1 验收：`py week04/check_d01.py` → `10/10 全 PASS`。

### W4D2 聚合函数 + GROUP BY / HAVING

- 聚合函数：`COUNT(*)` 数行数、`SUM(列)` 求和、`AVG(列)` 平均值（返回小数，常配 `ROUND(AVG(score), 1)`）、`MAX(列)`、`MIN(列)`；它们把一堆行压成一个值。
- `GROUP BY 列`：按这列分组，每组输出一行；`SELECT` 里只放分组列和聚合函数；**SELECT 里同时有普通列和聚合函数时就必须 GROUP BY**，否则整表压成一行（如 `student_id, SUM(score)` 不写 `group by student_id` 只返回 1 行）。
- `WHERE` 在分组前筛**行**（条件里不能放聚合函数，写了会报 `misuse of aggregate`）；`HAVING` 在分组后筛**组**（条件通常是聚合结果，如 `HAVING AVG(score) > 85`）。
- 执行顺序：FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT。
- `count(*)` / `count(列)` / `count(distinct 列)`：数条数人数用 `count(*)`；`count(列)` 只数该列非 NULL 的个数；`count(distinct 列)` 去重计数。别因为列里恰好没 NULL 就用 `count(列)` 代替 `count(*)`。
- 不等号看清需求：`>= 85` 和 `> 85` 结果不同（1、2 号平均分正好 85.0，`>=` 会多选两行）。
- 列名拼写：`exam_date`（date）不是 `exam_data`；`AVG` 与 `ROUND` 写法 `round(avg(score), 1)`。
- 多列排序：`order by count(*) desc, city` —— 先按人数降序，人数相同再按城市升序。
- `py week04/d02.py` 看结果、`py week04/check_d02.py` 验收；W4D2 验收：`10/10 全 PASS`。

### W4D3 多表查询 JOIN

- 数据分表存（`scores` 只有 `student_id` 没有姓名），`JOIN ... ON` 按 `students.id = scores.student_id` 把两表拼成一行；表起别名 `students s JOIN scores sc`，两个表都有的列（`id`）必须带前缀 `s.id`，否则报 `ambiguous column name: id`。缺 `ON` 会出笛卡尔积。
- `JOIN`（内连接）= 两边能配上的才留；`LEFT JOIN` = 左表全留、右表没有的补 `NULL`（Python 读出来是 `None`）。
- 找“没有奖学金的学生”必须 `LEFT JOIN ... WHERE sc.level IS NULL`；用 `JOIN` 会把没配上的行先丢掉，结果是空的。NULL 判断用 `IS NULL`，不能写 `= NULL`。
- `GROUP BY` 规则：把 `SELECT` 里**没套聚合函数的普通列**抄进 `GROUP BY`，再带上唯一键（`s.id`）防重名被合成一组：`select s.name, sum(sc.score) ... group by s.id, s.name`。漏写 `GROUP BY` 时 `SUM` 会把整表加成一个值只返回 1 行。
- 没有聚合函数就不要写 `GROUP BY`（q4 一开始的 `group by s.name, sc.subject` 多余，严格 SQL 还会报错）。
- `WHERE` 不能对聚合结果筛选（`where sum(...) > 250` 报 `misuse of aggregate`），要写在 `GROUP BY` 之后的 `HAVING sum(sc.score) > 250`。
- `ORDER BY` 可以按没出现在 `SELECT` 里的列排（如 `order by s.id`）。
- W4D3 验收：`py week04/check_d03.py` → `10/10 全 PASS`。
### W4D4 增删改（INSERT / UPDATE / DELETE）+ 事务

- `INSERT INTO students VALUES (...)` 写全列按建表顺序；更推荐写列名 `INSERT INTO scores (student_id, subject, score) VALUES (...)`，没写的列用默认值（`exam_date` 默认 `'2026-12-20'`）或 NULL（t3）。多行插入：VALUES 后多个元组用逗号隔开。`scores.id` 是 AUTOINCREMENT，**不要自己写**。
- 字符串用单引号；数字列写数字，不加引号也不带单位——t1 一开始把年龄写成 `'22 岁'`，表里存成字符串，和期望的整数 22 对不上。
- `UPDATE 表 SET 列=值, 列2=值2 WHERE ...`：改多列用逗号；右边可写表达式（`age = age + 1`、`score = score + 5`）。
- `DELETE FROM 表 WHERE ...`：**一次只能删一张表**；删有主从关系的数据（students 父表 / scores 子表）要写两条，用分号隔开：先删 `scores WHERE student_id = 12`，再删 `students WHERE id = 12`。有外键约束时先删父表会被拒绝；我们的库没开外键，顺序反了不报错但逻辑错。
- UPDATE / DELETE 漏写 WHERE = 改/删全表；写之前先 `SELECT COUNT(*) ... WHERE 同条件` 确认命中行数。
- 事务：`BEGIN;` 开始 → 中间写语句 → `COMMIT;` 保存 或 `ROLLBACK;` 全部撤销。t10 插入 99 号后 ROLLBACK，数据库里不能多出这个人。测试里可以用它“造数据→跑用例→回滚清理”。
- Python 里 sqlite3 执行增删改后要 `conn.commit()` 才真正保存（d04.py / check_d04.py 已在副本上处理并 commit）。
- `py week04/d04.py` 只看行数和最后两名学生；`py week04/check_d04.py` 才是判对错（每题在全新副本上单独执行，互不影响）。W4D4 验收：`10/10 全 PASS`。

### W4D5 Linux 常用命令 + 看日志

- 目录/看文件：`ls`、`ls -l`、`cd`、`pwd`、`cat`、`head -n 5 文件`（可写 `head -5`）、`tail -n 3 文件`、`tail -f 文件`（实时跟踪，Ctrl+C 退出）。
- `wc` 统计：`wc -l 文件` 行数（lines）、`wc -w 文件` 单词数（words，按空白分隔数）、`wc -c 文件` 字节数（bytes）、`wc -m 文件` 字符数（chars）；不加参数 `wc 文件` 一次显示“行数 词数 字节数”。app.log 实测：`wc -l` 30、`wc -w` 242、`wc -c` 2094（纯英文日志所以 `-c` 和 `-m` 都是 2094）；中文内容两者不同：`echo '中文 测试'` 是 4 个汉字+空格+换行，`wc -c` 14 字节（UTF-8 汉字 3 字节），`wc -m` 6 字符。**看日志、数行数用 `-l`，数内容大小用 `-c`，几乎不用 `-w`（中文按空格分词没意义）。**
- `grep`：`grep 'ERROR' app.log` 筛内容；`-n` 行号、`-c` 只数行数、`-i` 忽略大小写、`-v` 反选。**区分大小写时别乱加 `-i`**（会把 `error_log`、`/api/info` 之类误选进来），级别 ERROR/INFO 本来就是大写。
- Python 字符串里嵌引号：外层双引号、内层用单引号（`"grep 'ERROR' app.log"`），反之亦然，或关键词没空格时省引号；同一对引号嵌套会截断字符串报语法错。
- 管道 `|`：`grep 'status=500' app.log | wc -l`。**grep 后面必须带文件名**，漏写会从标准输入等数据——终端里看起来“卡死”，按 Ctrl+C 退出；脚本里会卡到超时。已给 d05.py 的 run_command 加 `stdin=subprocess.DEVNULL`，缺文件名时立即得 0 而不是挂起。
- 查进程/端口（了解）：Linux `ps -ef | grep java`、`netstat -tunlp | grep 8080`、`kill -9 PID`；PowerShell 对应 `Get-Process`、`Get-NetTCPConnection -LocalPort 8080`、`Stop-Process -Id PID -Force`，或 `tasklist | findstr`、`netstat -ano | Select-String ":8080"`；Git Bash 里 `ps -ef` 只列 MSYS 自己的进程，看 Windows 全部进程用 `ps -W`，`netstat -tunlp` 不被 Windows netstat 认，且 `kill -9` 杀不了 Windows PID（用 `taskkill //PID x //F`）。
- 日志样例（week04/logs）：`app.log` 30 行（时间/级别/模块/请求/状态码/耗时，ERROR 6 条、WARN 5 条、其余 INFO）；`access.log` 6 行（更简的访问记录）；`error.log` 13 行 = `grep -E "ERROR|WARN" app.log` 的结果。
- 查 bug 流程：`grep -n 'ERROR'` 找位置 → `grep -c` 看数量 → 看同一时间的上下文行（异常类型、URL、状态码）→ 写进 bug 报告。
- W4D5 验收：`py week04/check_d05.py` → `10/10 全 PASS`。

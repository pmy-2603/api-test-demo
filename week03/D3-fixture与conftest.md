# 第 3 周 · D3：fixture 前后置 + conftest.py

> 先看这一页（约 15 分钟），再看 `week03/test_d03.py` 和 `week03/conftest.py`。

## 1. 为什么需要 fixture

D1 的 TC05 里，每条要测 Cookie 的用例都得自己写一遍：

```python
s = requests.Session()
s.get("https://httpbin.org/cookies/set?name=pmy&value=ok", timeout=10)
```

如果 3 条用例都要“先登录/先拿 Cookie”，准备代码就得复制 3 份；用完还要关闭会话。这种“**用例执行前的准备 + 执行后的清理**”，pytest 用 **fixture** 统一管理。

## 2. fixture 怎么写、怎么用

`@pytest.fixture` 装饰一个普通函数；测试函数把 **fixture 的名字写成自己的参数**，pytest 会在执行测试前自动调用它，把 `return` 的值传进来：

```python
import pytest


@pytest.fixture
def number():
    return 42


def test_demo(number):   # 参数名和 fixture 函数名一样
    assert number == 42  # 不用写 number()，pytest 已经调过了
```

三件事看清楚：

1. fixture 函数不要以 `test_` 开头（它不是用例）；
2. 用例参数里**不要加括号调用**，只写名字；
3. 参数名必须和 fixture 函数名**完全一致**，写错会报 `fixture 'xxx' not found`。

## 3. yield：一个 fixture 管“前后置”

把 `return` 换成 `yield`，就能在同一个 fixture 里写准备和清理：

```python
@pytest.fixture
def resource():
    print("前置：准备")
    yield "ok"          # 交给用例使用
    print("后置：清理")   # 用例结束后执行，通过失败都会执行
```

执行顺序：`yield` 前面的代码 → 用例 → `yield` 后面的代码（清理）。一个 fixture 只能 `yield` 一次，`yield` 之后不要再 `return`。

## 4. scope：fixture 多久执行一次

`@pytest.fixture(scope=...)` 控制作用范围：

| scope | 含义 |
|---|---|
| `"function"` | 默认值；每条用例前各执行一次 |
| `"module"` | 一个 `.py` 文件只执行一次前置/后置 |
| `"session"` | 整个 pytest 运行期间只执行一次 |

像“公共地址”这种每条用例都一样的数据，用 `scope="session"` 就够了，不用每条用例都重建。

## 5. conftest.py：把公共 fixture 放到文件夹里

`conftest.py` 是 pytest 的**约定文件名**，不用在用例里 `import`：

- 放在某个文件夹里（今天是 `week03/conftest.py`），这个文件夹及子文件夹下的所有 `test_*.py` 都能直接用里面的 fixture；
- 用例照常只写参数名，pytest 自动去同目录的 `conftest.py` 里找；
- 只有用例把 fixture 名写进参数才会执行它，所以放进 `conftest.py` **不会影响** `test_d01.py`、`test_d02.py`；
- `conftest.py` 里只放 fixture 和配置，不放 `test_` 用例。

## 6. 容易踩的坑

1. `@pytest.fixture` 前忘了 `import pytest`；
2. 用例参数名和 fixture 名差一个字母 → `fixture 'xxx' not found`；
3. 用了 `yield` 还写 `return s` → 语法上不报错，但 `yield` 后面的清理代码就成死代码了；
4. fixture 不会自动执行（除非写 `autouse=True`，今天先不用），必须被用例参数点名；
5. 拼接 URL 时注意 `base_url` 末尾不要带 `/`，否则会拼出 `https://httpbin.org//get`。

## 7. 今天写什么

1. 打开 `week03/conftest.py`：按注释写 `base_url` fixture（`scope="session"`，返回 `"https://httpbin.org"`）；
2. 打开 `week03/test_d03.py`：先补两个本地 fixture（`logged_session` 用 `yield`，`tracked` 用来观察前后置），再完成 5 个测试函数；
3. 所有请求加 `timeout=10`；用例里不写 `print`；
4. 写完运行：

```bash
py -m pytest week03/test_d03.py -v
```

期望最后一行：

```
5 passed in ...
```

**注意**：TC05 验证的是“TC04 用完 `tracked` 之后的清理是否执行”，依赖 TC04 先运行，所以**必须整文件运行**，不要用 `-k` 单独挑 TC05。

**自检（可选，看前后置执行顺序）**：

```bash
py -m pytest week03/test_d03.py -v --setup-show
```

输出里会出现 `SETUP` / `TEARDOWN` 标记，能直接看到每个 fixture 什么时候建立、什么时候清理。

**配套视频**（B站 BV18K411m7FH，同一门课）：
- P5《pytest之测试用例前后置固件》约 11 分钟
- P6《pytest之使用fixture实现前后置》约 14 分钟
- （P8《pytest之fixture结合conftest.py文件使用》约 24 分钟，超今天的看视频预算，先看这一页代替）

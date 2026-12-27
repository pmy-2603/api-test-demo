# 第 3 周 · D1：pytest 入门（把 d05 的 runner 交给 pytest）

> 先看这一页（约 15 分钟），再打开 `week03/test_d01.py` 写。

## 1. 为什么不再自己写 runner

`week02/d05.py` 底部那段 `CASES` + `main()` 是你手写的 runner：逐条调函数、接住异常、打印 `[PASS]/[FAIL]`、数通过了几条。

它有三个问题：

- 只能跑这一个文件的 5 条用例，文件一多就没法统一跑；
- 失败只打印一行 `[FAIL] 标题`，**不知道哪一行断言错了、实际值是多少、期望值是多少**；
- 每次运行都真的要请求一遍 httpbin，串行、慢；也没法只挑某几条跑。

**pytest 就是替你做这些事的工具**：自动找用例、自动逐条执行、自动给出详细失败原因和汇总，还能一键只跑某一条。

---

## 2. pytest 找用例的两条规矩（必须遵守，否则它看不见）

1. **文件名**：`test_*.py` 或 `*_test.py`
   （`d01.py` 不行，`test_d01.py` 才可以）
2. **函数名**：以 `test_` 开头，且不带参数
   （`test_tc01_get_ok` 可以，`tc01_get_ok` 不行）

所以 `week02/d05.py` 里那 5 个函数名已经符合规矩，**换到 `test_xxxx.py` 文件里 pytest 就能直接认出来**。唯一的区别是：**不用再写 runner、不用自己接异常**，pytest 会接住 `AssertionError` 并记为 FAILED。

---

## 3. 怎么运行、怎么看结果

在项目根目录的 Terminal 里：

```bash
# 跑一个文件，逐条显示（-v = verbose）
py -m pytest week03/test_d01.py -v

# 只跑名字里带 tc03 的用例
py -m pytest week03/test_d01.py -k "tc03" -v

# 遇到第一条失败就停
py -m pytest week03/test_d01.py -x

# 失败时只打印简短回溯，不刷屏
py -m pytest week03/test_d01.py --tb=short
```

全部通过时输出长这样（时间数字每次不同）：

```
week03/test_d01.py::test_tc01_get_ok PASSED                              [ 16%]
week03/test_d01.py::test_tc02_post_json PASSED                           [ 33%]
...
============================== 6 passed in 3.21s ===============================
```

有一条失败时：

```
week03/test_d01.py::test_tc03_not_found FAILED                           [ 50%]
=========================== FAILURES ===========================
_________________________ test_tc03_not_found _________________________
    def test_tc03_not_found():
        r = requests.get("https://httpbin.org/status/404")
>       assert r.status_code == 200
E       assert 404 == 200
E        +  where 404 = <Response [404]>.status_code
=========================== 1 failed, 5 passed in 3.40s ========================
```

**学会看这几处**：
- `FAILED` 或 `PASSED`：这条用例的结果；
- `>` 那一行：**出错的那行代码**；
- `E assert 404 == 200`：**实际值 404，你写的预期是 200**。这是 pytest 比手写 runner 强的地方——直接告诉你实际值和预期值；
- 最后一行：`1 failed, 5 passed`，总结。

---

## 4. 断言还是老样子：`assert`

pytest 不需要 `unittest.TestCase`，也不用 `assertEqual` 这类方法，**就是普通的 `assert 条件`**。断言不成立 → 抛 `AssertionError` → pytest 判 FAILED。

唯一的小升级：可以加一句失败提示（以后排查有用，现在了解即可）：

```python
assert r.status_code == 200, f"期望 200，实际 {r.status_code}"
```

---

## 5. 响应头和请求头别再混了

今天新加一条用**响应头**的用例，正好把之前的坑钉死：

```python
r = requests.post("https://httpbin.org/post", json={"name": "pmy", "score": 88})
r.headers["Content-Type"]     # 响应头：服务器说它返回的内容是 application/json
r.json()["headers"]           # 响应体里回显的「请求头」：你发过去的 Content-Type
```

- `r.headers` 是**响应头**（服务器给你的）；
- `r.json()["headers"]` 是 httpbin 回显的**请求头**（你发给它的）。

两者都有 `Content-Type`，值都是 `application/json`，但来源完全不同。

---

## 6. 今天写什么

打开 `week03/test_d01.py`，按文件顶部注释写 6 个测试函数：

- TC01 ~ TC05 与 `week02/d05.py` 一一对应（内容一样，只是换个文件、去掉 runner）；
- **TC06 是新的**：GET `/get`，断言响应头 `Content-Type` 是 `application/json`，且 `r.json()["args"] == {}`（没传参数，回显应为空字典）；
- 每个请求都加 `timeout=10`（避免网络卡死时干等）；
- 函数里不写 `print`。

写完运行 `py -m pytest week03/test_d01.py -v`，看到 **6 passed** 才算过。

**再做一个自检**：故意把 TC03 的 `404` 改成 `200` 跑一次，看懂 `FAILED` 和 `E assert ...` 的输出；看完改回 `404`，确认恢复 6 passed。这就是下周要反复练的“看失败报告找 bug”。

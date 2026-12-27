# 第 3 周 · D1：pytest 入门
# 运行：在项目根目录 Terminal 里执行  py -m pytest week03/test_d01.py -v
# 通过标准：输出最后一行是  6 passed
# （注意：文件名必须是 test_d01.py，函数名以 test_ 开头，pytest 才认）
#
# 先看完 week03/D1-pytest入门.md，再实现下面 6 个测试函数（函数名别改）。
# 每个函数里只写：发请求 + assert 断言；不要 print、不要自己 try/except、不要写 runner。
# 每个 requests 调用都加 timeout=10。
#
# TC01 test_tc01_get_ok：
#   GET https://httpbin.org/get，params={"name": "pmy", "page": 2}，headers={"X-Test": "pmy"}
#   断言：状态码 200；args["name"]=="pmy"；args["page"]=="2"；headers["X-Test"]=="pmy"
#
# TC02 test_tc02_post_json：
#   POST https://httpbin.org/post，json={"name": "pmy", "score": 88}
#   断言：状态码 200；回显 json["name"]=="pmy"；回显 json["score"]==88；
#         回显请求头 Content-Type 包含 "application/json"
#
# TC03 test_tc03_not_found：
#   GET https://httpbin.org/status/404，断言状态码 404
#
# TC04 test_tc04_wrong_password：
#   GET https://httpbin.org/basic-auth/pmy/123456，auth=("pmy", "wrong")，断言状态码 401
#
# TC05 test_tc05_session_cookie：
#   用 requests.Session() 先访问 https://httpbin.org/cookies/set?name=pmy&value=ok
#   再访问 https://httpbin.org/cookies，断言返回 cookies["name"] == "pmy"
#
# TC06 test_tc06_response_header（新）：
#   GET https://httpbin.org/get（不传任何参数）
#   断言：状态码 200；响应头 Content-Type 是 "application/json"；回显 args 是空字典 {}
#
# 完成后的自检（看懂失败报告）：
#   把 TC03 的 404 故意改成 200 跑一次，观察 FAILED 和 E assert 那几行，然后改回 404。

import requests


def test_tc01_get_ok():
    raise NotImplementedError("TODO")


def test_tc02_post_json():
    raise NotImplementedError("TODO")


def test_tc03_not_found():
    raise NotImplementedError("TODO")


def test_tc04_wrong_password():
    raise NotImplementedError("TODO")


def test_tc05_session_cookie():
    raise NotImplementedError("TODO")


def test_tc06_response_header():
    raise NotImplementedError("TODO")

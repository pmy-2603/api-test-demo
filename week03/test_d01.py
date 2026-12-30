# 第 3 周 · D1：pytest 入门
# 运行：在项目根目录 Terminal 里执行  py -m pytest week03/test_d01.py -v
# 通过标准：输出最后一行是  6 passed
# （注意：文件名必须是 test_d01.py，函数名以 test_ 开头，pytest 才认）
#
# 先看完 week03/D1-pytest入门.md，再实现下面 6 个测试函数（函数名别改）。
# 每个函数里只写：发请求 + assert 断言；不要 print、不要自己 try/except、不要写 runner。
# 每个 requests 调用都加 timeout=10。
# 每条需求写在对应函数上方，不用往上翻。
# 注意：预期里的“与发送的一致”包含类型——自己去想 URL 参数和 JSON 数字在回显里各是什么类型。
#
# 完成后的自检（看懂失败报告）：
#   把 TC03 的 404 故意改成 200 跑一次，观察 FAILED 和 E assert 那几行，然后改回 404。

import requests
import pytest


# TC01 查询参数与自定义请求头
#   操作：GET https://httpbin.org/get；查询参数 name 为 pmy、page 为 2；再带一个自定义请求头 X-Test，值为 pmy
#   预期：状态码 200；回显中收到的查询参数与发送的一致；回显的请求头里有 X-Test 且值正确
@pytest.mark.smoke
def test_tc01_get_ok():
    r = requests.get("https://httpbin.org/get",params={"name": "pmy", "page": 2},headers={"X-Test": "pmy"},timeout=10)
    assert r.status_code == 200
    data=r.json()
    assert data["args"]["name"] == "pmy"
    assert data["args"]["page"] == "2"
    assert data["headers"]["X-Test"] == "pmy"


# TC02 JSON 提交
#   操作：POST https://httpbin.org/post，提交 JSON 内容：name 为 pmy，score 为 88
#   预期：状态码 200；回显中提交的内容与发送的一致；回显的请求头表明请求内容是 JSON 类型
@pytest.mark.smoke
def test_tc02_post_json():
    r2 = requests.post("https://httpbin.org/post",json={"name": "pmy", "score": 88},timeout=10)
    assert r2.status_code == 200
    data2=r2.json()
    assert data2['json']["name"] == "pmy"
    assert data2['json']["score"] == 88
    assert data2['headers']['Content-Type'] == "application/json"



# TC03 资源不存在
#   操作：GET https://httpbin.org/status/404
#   预期：状态码 404
def test_tc03_not_found():
    r3 = requests.get("https://httpbin.org/status/404",timeout=10)
    assert r3.status_code == 404


# TC04 密码错误
#   操作：GET https://httpbin.org/basic-auth/pmy/123456，用 Basic 认证提交用户名 pmy、密码 wrong
#   预期：状态码 401
def test_tc04_wrong_password():
    r4 = requests.get("https://httpbin.org/basic-auth/pmy/123456",auth=("pmy", "wrong"),timeout=10)
    assert r4.status_code == 401


# TC05 会话保持 Cookie
#   操作：先 GET https://httpbin.org/cookies/set?name=pmy&value=ok 让服务器下发 Cookie（name 为 pmy、value 为 ok）；
#        再用同一个会话 GET https://httpbin.org/cookies 读取服务器持有的 Cookie
#   预期：服务器持有的 Cookie 中，name 的值为 pmy
def test_tc05_session_cookie():
    s = requests.Session()
    s.get("https://httpbin.org/cookies/set?name=pmy&value=ok",timeout=10)
    r5 = s.get("https://httpbin.org/cookies",timeout=10)
    data5 = r5.json()
    assert data5['cookies']["name"] == "pmy"



# TC06 响应头（新）
#   操作：GET https://httpbin.org/get，不带任何参数
#   预期：状态码 200；服务器响应头声明返回内容类型为 JSON；回显的查询参数为空
def test_tc06_response_header():
    r6 = requests.get("https://httpbin.org/get",timeout=10)
    assert r6.status_code == 200
    assert r6.headers["Content-Type"] == "application/json"
    assert r6.json()['args'] == {}

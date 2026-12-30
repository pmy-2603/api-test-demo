# 第 3 周 · D3：fixture 前后置 + conftest.py
# 运行：在项目根目录 Terminal 里执行  py -m pytest week03/test_d03.py -v
# 通过标准：最后一行是  5 passed
#
# 先看完 week03/D3-fixture与conftest.md，再动手：
#   1. 先把 week03/conftest.py 里的 base_url fixture 写好；
#   2. 再在下面把两个本地 fixture 补完，并完成 5 个测试函数（函数名别改）。
# 规则：请求都加 timeout=10；用例里不写 print；不要用 -k 单独跑 TC05（它依赖 TC04 先运行）。

import pytest
import requests

events = []


# ---------------------------------------------------------------
# 本地 fixture 1：logged_session（用 yield 管前后置）
#   前置：创建 requests.Session()，GET https://httpbin.org/cookies/set?name=pmy&value=ok（让服务器下发 Cookie）
#   产出：yield 这个 Session（让用例能拿到它）
#   后置：调用 s.close() 关闭会话
@pytest.fixture
def logged_session():
    s = requests.Session()
    s.get("https://httpbin.org/cookies/set?name=pmy&value=ok",timeout=10)
    yield s
    s.close()


# ---------------------------------------------------------------
# 本地 fixture 2：tracked（用来观察前后置有没有执行）
#   前置：向模块级列表 events 追加字符串 "setup"
#   产出：yield 字符串 "ready"
#   后置：向列表 events 追加字符串 "teardown"
@pytest.fixture
def tracked():
    events.append("setup")
    yield "ready"
    events.append("teardown")


# ---------------------------------------------------------------
# TC01 使用 conftest 里的公共 fixture
#   参数：base_url
#   操作：GET {base_url}/get，查询参数 who 为 pmy
#   预期：状态码 200；回显的查询参数中 who 为 pmy
@pytest.mark.smoke
def test_tc01_use_base_url(base_url):
    r = requests.get(f"{base_url}/get",params={"who":"pmy"},timeout=10)
    assert r.status_code == 200
    assert r.json()['args']['who'] == "pmy"


# ---------------------------------------------------------------
# TC02 用 fixture 读取 Cookie（name）
#   参数：logged_session、base_url
#   操作：用 logged_session GET {base_url}/cookies
#   预期：状态码 200；服务器持有的 Cookie 中 name 为 pmy
@pytest.mark.smoke
def test_tc02_cookie_name(logged_session, base_url):
    r1 = logged_session.get(f"{base_url}/cookies", timeout=10)
    assert r1.status_code == 200
    assert r1.json()['cookies']['name'] == "pmy"


# ---------------------------------------------------------------
# TC03 用 fixture 读取 Cookie（value）
#   参数：logged_session、base_url
#   操作：用 logged_session GET {base_url}/cookies
#   预期：状态码 200；服务器持有的 Cookie 中 value 为 ok
def test_tc03_cookie_value(logged_session, base_url):
    r1 = logged_session.get(f"{base_url}/cookies", timeout=10)
    assert r1.status_code == 200
    assert r1.json()['cookies']['value'] == "ok"


# ---------------------------------------------------------------
# TC04 验证 fixture 的前置
#   参数：tracked
#   预期：tracked 的值是 "ready"；此时 events 等于 ["setup"]（后置还不会执行）
def test_tc04_setup(tracked):
    assert tracked == "ready"
    assert events == ["setup"]


# ---------------------------------------------------------------
# TC05 验证 fixture 的后置
#   参数：无
#   预期：此时 events 等于 ["setup", "teardown"]（上一条用完 tracked 后，后置确实执行了）
def test_tc05_teardown():
    assert events == ["setup", "teardown"]

# 第 2 周 · D5：综合 5 条用例（函数式小套件，周五/加练）
# 运行：在项目根目录 Terminal 里执行  py week02/d05.py
# 要求：输出必须和下面 6 行逐字一致（冒号是全角，空格一个不能差）
#
# [PASS] TC01 GET 正常请求
# [PASS] TC02 POST 提交 JSON
# [PASS] TC03 资源不存在
# [PASS] TC04 密码错误
# [PASS] TC05 Session 保持 Cookie
# 合计：5 条用例，通过 5 条，失败 0 条
#
# 先看完 week02/D5-综合5条用例.md，再实现下面 5 个函数（函数名别改）。
# 每个函数里只写：发请求 + assert 断言；不要 print、不要自己 try/except。
# 底部的 CASES 和 main 是 runner，已经写好，不要改。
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

import requests


def test_tc01_get_ok():
    r = requests.get( "https://httpbin.org/get",params={"name": "pmy", "page": 2},headers={"X-Test": "pmy"})
    assert r.status_code == 200
    data = r.json()
    assert data['args']['name'] == "pmy"
    assert data['args']['page'] == "2"
    assert data['headers']['X-Test'] == 'pmy'


def test_tc02_post_json():
    r2 = requests.post("https://httpbin.org/post",json={"name": "pmy", "score": 88})
    assert r2.status_code == 200
    data2 = r2.json()
    assert data2['json']['name'] == "pmy"
    assert data2['json']['score'] == 88
    assert data2['headers']['Content-Type'] == "application/json"

def test_tc03_not_found():
    r3 = requests.get("https://httpbin.org/status/404")
    assert r3.status_code == 404


def test_tc04_wrong_password():
    r4 = requests.get("https://httpbin.org/basic-auth/pmy/123456",auth=("pmy", "wrong"))
    assert r4.status_code == 401


def test_tc05_session_cookie():
    s = requests.Session()
    s.get("https://httpbin.org/cookies/set?name=pmy&value=ok")
    r5 = s.get("https://httpbin.org/cookies")
    data3 = r5.json()
    assert data3['cookies']['name'] == "pmy"


# ===== 下面这条 runner 已写好，不要改 =====

CASES = [
    ("TC01 GET 正常请求", test_tc01_get_ok),
    ("TC02 POST 提交 JSON", test_tc02_post_json),
    ("TC03 资源不存在", test_tc03_not_found),
    ("TC04 密码错误", test_tc04_wrong_password),
    ("TC05 Session 保持 Cookie", test_tc05_session_cookie),
]


def main():
    passed = 0
    for title, func in CASES:
        try:
            func()
        except AssertionError:
            print(f"[FAIL] {title}")
        except Exception as e:
            print(f"[ERROR] {title}：{type(e).__name__}")
        else:
            print(f"[PASS] {title}")
            passed += 1
    print(f"合计：{len(CASES)} 条用例，通过 {passed} 条，失败 {len(CASES) - passed} 条")


if __name__ == "__main__":
    main()

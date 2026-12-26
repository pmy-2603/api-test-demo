# 第 2 周 · D4：Token 认证 + Cookie / Session
# 运行：在项目根目录 Terminal 里执行  py week02/d04.py
# 要求：输出必须和下面 6 行逐字一致（冒号是全角，空格一个不能差）
#
# 无 Token：401
# Bearer 正确：200
# Token 值：abc123
# Bearer 格式错误：401
# Session Cookie：pmy
# 普通请求 Cookie：无
#
# 先看完 week02/D4-Token与Session.md，再自己写代码（本题不给逐步提示）。
# 要用到的地址：
#   Token 接口：https://httpbin.org/bearer
#     - 不带 Authorization 头 → 401
#     - headers={"Authorization": "Bearer abc123"} → 200
#     - headers={"Authorization": "Token abc123"} → 401
#   Cookie 接口：https://httpbin.org/cookies/set?name=pmy&value=ok 和 https://httpbin.org/cookies
#     - 用 requests.Session() 访问 set 后再访问 /cookies
#     - 不用 Session，直接 requests.get 访问 /cookies
# 要求：每行输出前用 assert 断言状态码/响应内容；最后一行“普通请求 Cookie：无”仅在 cookies 为空时打印。

import requests

headers = {"Authorization": "Bearer abc123"}
r = requests.get("https://httpbin.org/bearer")
assert r.status_code == 401
print(f"无 Token：{r.status_code}")

r1 = requests.get("https://httpbin.org/bearer",headers = headers)
assert r1.status_code == 200
data = r1.json()
assert data['authenticated'] is True
assert data["token"] == "abc123"
print(f"Bearer 正确：{r1.status_code}")
print(f"Token 值：{data['token']}")

r2= requests.get("https://httpbin.org/bearer",headers ={"Authorization": "Token abc123"})
assert r2.status_code == 401
print(f"Bearer 格式错误：{r2.status_code}")

#   Cookie 接口：https://httpbin.org/cookies/set?name=pmy&value=ok 和 https://httpbin.org/cookies
#     - 用 requests.Session() 访问 set 后再访问 /cookies
#     - 不用 Session，直接 requests.get 访问 /cookies
# 要求：每行输出前用 assert 断言状态码/响应内容；最后一行“普通请求 Cookie：无”仅在 cookies 为空时打印。
s = requests.session()
s.get("https://httpbin.org/cookies/set?name=pmy&value=ok")
r3 = s.get("https://httpbin.org/cookies")
data1 = r3.json()
assert data1['cookies']['name'] == 'pmy'
print(f"Session Cookie：{data1['cookies']['name']}")

r4 = requests.get("https://httpbin.org/cookies")
assert r4.json()['cookies'] == {}
print("普通请求 Cookie：无")
# 第 2 周 · D3：接口测试用例设计（等价类 + 正常/异常用例）
# 运行：在项目根目录 Terminal 里执行  py week02/d03.py
# 要求：输出必须和下面 7 行逐字一致（冒号是全角，空格一个不能差）
#
# TC01 正确凭证：200 PASS
# TC02 密码错误：401 PASS
# TC03 用户名错误：401 PASS
# TC04 未带凭证：401 PASS
# TC05 资源不存在：404 PASS
# TC06 服务端异常：500 PASS
# 合计：6 条用例，全部通过
#
# 先看完 week02/D3-接口用例设计.md，再填下面的 TODO。

import requests

AUTH_URL = "https://httpbin.org/basic-auth/pmy/123456"

# TODO 1：TC01 正确凭证（有效等价类）
#         GET AUTH_URL，用 auth=("pmy", "123456")，响应存到 r
#         assert 状态码 == 200
#         data = r.json()；assert data["authenticated"] is True；assert data["user"] == "pmy"
#         打印：TC01 正确凭证：200 PASS
r = requests.get(AUTH_URL,auth = ("pmy","123456"))
assert r.status_code == 200
data = r.json()
assert data['authenticated'] is True
assert data['user'] == 'pmy'
print(f"TC01 正确凭证：{r.status_code} PASS")

# TODO 2：TC02 密码错误（无效等价类：只错密码）
#         GET AUTH_URL，用 auth=("pmy", "wrong")，响应存到 r2
#         assert 状态码 == 401
#         打印：TC02 密码错误：401 PASS
r2 = requests.get(AUTH_URL,auth = ("pmy","wrong"))
assert r2.status_code == 401
print(f"TC02 密码错误：{r2.status_code} PASS")


# TODO 3：TC03 用户名错误（无效等价类：只错用户名）
#         GET AUTH_URL，用 auth=("other", "123456")，响应存到 r3
#         assert 状态码 == 401
#         打印：TC03 用户名错误：401 PASS
r3 = requests.get(AUTH_URL,auth = ("other","123456"))
assert r3.status_code == 401
print(f"TC03 用户名错误：{r3.status_code} PASS")


# TODO 4：TC04 未带凭证（无效等价类：完全不带）
#         GET AUTH_URL，不传 auth，响应存到 r4
#         assert 状态码 == 401
#         打印：TC04 未带凭证：401 PASS
r4 = requests.get(AUTH_URL)
assert r4.status_code == 401
print(f"TC04 未带凭证：{r4.status_code} PASS")


# TODO 5：TC05 资源不存在（异常场景）
#         GET https://httpbin.org/status/404，响应存到 r5
#         assert 状态码 == 404
#         打印：TC05 资源不存在：404 PASS
r5 = requests.get("https://httpbin.org/status/404")
assert r5.status_code == 404
print(f"TC05 资源不存在：{r5.status_code} PASS")

# TODO 6：TC06 服务端异常（异常场景）
#         GET https://httpbin.org/status/500，响应存到 r6
#         assert 状态码 == 500
#         打印：TC06 服务端异常：500 PASS
r6 = requests.get("https://httpbin.org/status/500")
assert r6.status_code == 500
print(f"TC06 服务端异常：{r6.status_code} PASS")


# TODO 7：打印最后一行：合计：6 条用例，全部通过
print("合计：6 条用例，全部通过")
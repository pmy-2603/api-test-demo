# 第 2 周 · D1：用 requests 调第一个接口
# 运行：在项目根目录 Terminal 里执行  py week02/d01.py
# 要求：输出必须和下面 5 行逐字一致（冒号是全角，空格一个不能差）
#
# 状态码：200
# 用户名：pmy-2603
# 公开仓库数：1
# 断言通过：状态码 200
# 404 用例通过：用户不存在
#
# 先看完 week02/D1-接口入门.md，再填下面的 TODO。

import requests

# TODO 1：请求 https://api.github.com/users/pmy-2603
#         把响应对象存到变量 r 里（用 requests.get(...)）
path = "https://api.github.com/users/pmy-2603"
r = requests.get(path)


# TODO 2：打印状态码，格式：状态码：{r.status_code}
print(f"状态码：{r.status_code}")


# TODO 3：用 r.json() 取到字典存到 data；
#         打印 data["login"] 和 data["public_repos"]，格式见上面注释
data = r.json()
print(f"用户名：{data['login']}")
print(f"公开仓库数：{data['public_repos']}")


# TODO 4：用 assert 断言 r.status_code == 200，通过后打印：断言通过：状态码 200
assert r.status_code == 200
print(f"断言通过：状态码 {r.status_code}")

# TODO 5：再请求一个不存在的用户 https://api.github.com/users/no-such-user-pmy-2603
#         把响应存到变量 r404，断言它的状态码是 404，
#         通过后打印：404 用例通过：用户不存在

r404 = requests.get("https://api.github.com/users/no-such-user-pmy-2603")
assert r404.status_code == 404
print(f"{r404.status_code} 用例通过：用户不存在")

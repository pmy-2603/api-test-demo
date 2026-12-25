# 第 2 周 · D2：查询参数 params、请求头 headers、POST
# 运行：在项目根目录 Terminal 里执行  py week02/d02.py
# 要求：输出必须和下面 7 行逐字一致（冒号是全角，空格一个不能差）
#
# GET 状态码：200
# GET 参数 name：pmy
# GET 参数 page：2
# 请求头 X-Test：pmy
# POST 状态码：200
# POST 回显：pmy 88
# 404 状态码：404
#
# 先看完 week02/D2-请求参数与POST.md，再填下面的 TODO。

import requests

# TODO 1：GET https://httpbin.org/get
#         带查询参数 params={"name": "pmy", "page": 2}
#         带请求头 headers={"X-Test": "pmy"}
#         把响应对象存到 r


# TODO 2：打印状态码，格式：GET 状态码：{r.status_code}


# TODO 3：用 r.json() 取到字典存到 data
#         打印 data["args"]["name"]，格式：GET 参数 name：pmy
#         打印 data["args"]["page"]，格式：GET 参数 page：2


# TODO 4：打印 data["headers"]["X-Test"]，格式：请求头 X-Test：pmy


# TODO 5：POST https://httpbin.org/post
#         用 json= 提交 {"name": "pmy", "score": 88}
#         响应存到 r_post，打印状态码，格式：POST 状态码：{r_post.status_code}


# TODO 6：用 assert 断言 r_post.status_code == 200
#         pdata = r_post.json()
#         断言 pdata["json"]["name"] == "pmy" 且 pdata["json"]["score"] == 88
#         打印 pdata["json"]["name"] 和 pdata["json"]["score"]，格式：POST 回显：pmy 88


# TODO 7：GET https://httpbin.org/status/404，存到 r404
#         用 assert 断言 r404.status_code == 404
#         打印状态码，格式：404 状态码：404

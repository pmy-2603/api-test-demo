# W2D4 · Token 认证 + Cookie / Session 保持登录态（20 分钟看完）

> 今天的重点：**登录成功后，后面的接口怎么“证明你还登录着”**。
> 两种最常见的方式：请求头里带 Token；用 Session 自动保存 Cookie。

## 1. Token 认证：登录后带上通行证

实际工作里，登录接口成功后会返回一段字符串，叫 **Token（令牌）**。之后每次调其他接口，都要在请求头里带上它：

```python
headers = {"Authorization": "Bearer abc123"}
r = requests.get("https://httpbin.org/bearer", headers=headers)
```

- 格式固定：`Bearer` + 一个空格 + token 值（`Bearer abc123`）；
- 请求头名字叫 `Authorization`；
- httpbin 的 `/bearer` 接口只检查格式：**缺这个头、或者前缀不是 `Bearer `（比如写成 `Token abc123`）→ 返回 401**；写对了 → 200，并在响应里回显 `{"authenticated": true, "token": "abc123"}`。
- 注意：httpbin 不校验 token 的内容对不对（`Bearer wrong` 也是 200），所以“token 值错误”这种用例这里测不了，不要编。

和昨天的 Basic 认证对比：

| | Basic 认证 | Bearer Token |
|---|---|---|
| 请求头 | `Authorization: Basic ...`（账号密码编码） | `Authorization: Bearer <token>` |
| 是谁给的 | 账号密码 | 登录接口发给你的 |
| 常见程度 | 少（内部系统） | **多**（现在主流） |

昨天用的 `auth=("pmy","123456")` 是 requests 帮你拼 Basic 头；Token 没有专用参数，直接手写 `headers={"Authorization": "Bearer ..."}`。

## 2. Cookie 和 Session：让 requests “记住”登录态

HTTP 本身是**无状态**的：每个请求都是独立的，服务器不记得你上一个请求干过什么。那登录状态怎么保持？

- 服务器在登录响应里下发 `Set-Cookie`，客户端浏览器/程序保存下来；
- 以后每次请求自动带上这个 Cookie，服务器就知道“还是刚才那个人”。

`requests.get()` 每次都是“新客户端”，**不会自动记住上一次的 Cookie**。要记住，用 `requests.Session()`：

```python
s = requests.Session()                      # 开一个会话（相当于开一个浏览器窗口）
s.get("https://httpbin.org/cookies/set?name=pmy&value=ok")   # 服务器下发 Cookie，s 自动存下
r = s.get("https://httpbin.org/cookies")   # s 自动带上 Cookie
print(r.json())                            # {"cookies": {"name": "pmy", "value": "ok"}}
print(s.cookies.get_dict())                # {"name": "pmy", "value": "ok"}
```

对比不建 Session 的普通请求：

```python
r = requests.get("https://httpbin.org/cookies")
print(r.json())    # {"cookies": {}}   —— 没记住，空的
```

要点：

- `requests.Session()` 创建的对象 `s`，用它发请求（`s.get` / `s.post`），Cookie 就会**自动存、自动带**，不用自己管；
- 普通的 `requests.get` 和 `s.get` 互不相通，每次各管各的；
- httpbin 的 `/cookies/set?name=pmy&value=ok` 是 302 重定向到 `/cookies`，requests 默认会自动跟着跳转，所以一次 `s.get` 后 Cookie 就已经存进来了；
- `/cookies` 返回 `{"cookies": {...}}`，键是 cookie 名，值是 cookie 值。

## 3. 断言写什么

- Token 用例：断言状态码 + 响应字段（`authenticated is True`、`token == "abc123"`）；
- Cookie 用例：断言 `/cookies` 返回里 `cookies` 字典的 `name` 等于 `"pmy"`；普通请求断言返回的 `cookies` 是空的 `{}`（`assert r.json()["cookies"] == {}`）。

## 4. 今天的输出要求（`week02/d04.py`）

```
无 Token：401
Bearer 正确：200
Token 值：abc123
Bearer 格式错误：401
Session Cookie：pmy
普通请求 Cookie：无
```

- 每行里的数字/值都从响应里取，不要写死；
- 这 6 行全部通过断言后才打印出来；加上恰当的 `assert`，断言内容自己判断；
- 这份骨架**不给逐步提示**了，按上面的要求自己写；卡住先自己查 10 分钟，再带着“我写到哪、报什么错”来问。

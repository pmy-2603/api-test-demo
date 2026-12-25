# W2D2 · 查询参数、请求头、POST（20 分钟看完）

> 昨天只会发最简单的 GET。今天给请求加三样东西：`params`、`headers`、`json`。

## 1. 查询参数 params

带参数的 GET，URL 长这样：

```
https://httpbin.org/get?name=pmy&page=2
```

`?` 后面是参数，多个参数用 `&` 连。用 requests 不用自己拼：

```python
r = requests.get("https://httpbin.org/get", params={"name": "pmy", "page": 2})
print(r.url)   # https://httpbin.org/get?name=pmy&page=2
```

- `params` 传一个**字典**，requests 自动拼到 URL 后面，还会自动处理中文、空格
- 服务器收到的参数全是**字符串**：`page` 传的是数字 2，回显回来是 `"2"`
- httpbin 会把收到的参数放在响应 JSON 的 `args` 里：`data["args"]["name"]`

## 2. 请求头 headers

请求头是随请求带过去的“附加信息”，也是字典：

```python
r = requests.get("https://httpbin.org/get", headers={"X-Test": "pmy"})
```

常用请求头：`User-Agent`（客户端是谁）、`Content-Type`（请求体格式）、`Authorization`（登录凭证）。

httpbin 把收到的请求头放在响应 JSON 的 `headers` 里：`data["headers"]["X-Test"]`。

## 3. POST 提交 JSON

POST 是“提交数据”，数据放在**请求体**里：

```python
r = requests.post("https://httpbin.org/post", json={"name": "pmy", "score": 88})
```

- 参数名是 `json=`（不是 `data=`）：传字典进去，requests 自动转成 JSON 字符串，并自动加上 `Content-Type: application/json` 请求头
- httpbin 把收到的 JSON 原样放在响应的 `json` 字段里：`data["json"]["name"]`
- 状态码是 200

`data=` 和 `json=` 的区别（现在知道就行）：`data=字典` 会按表单格式 `name=pmy&score=88` 发，`json=字典` 发的是 JSON。接口要 JSON 就用 `json=`。

## 4. 断言不只是看状态码

昨天只断言 `status_code`。今天要断言**返回的内容**，否则接口返回 200 但数据不对也测不出来：

```python
assert r.status_code == 200
assert data["args"]["name"] == "pmy"
```

注意比较类型：`data["args"]["page"]` 是字符串 `"2"`，不是数字 `2`。

## 5. 今天的用例

| 用例 | 请求 | 断言 |
|---|---|---|
| GET 带参数 | `/get` + params + headers | 200；`args.name == "pmy"`；`args.page == "2"`；`headers.X-Test == "pmy"` |
| POST 提交 | `/post` + json | 200；`json.name == "pmy"`；`json.score == 88` |
| 404 | `/status/404` | 404 |

## 6. 步骤

1. 看完这张卡（20 分钟）
2. 打开 `week02/d02.py`，填完 7 个 TODO
3. 项目根目录 Terminal 运行：`py week02/d02.py`
4. 输出和文件顶部注释里的 7 行逐字一致
5. 补笔记、commit、push

卡住就问我。

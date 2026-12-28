# 第 3 周 · D2：参数化用例 + 跳过标记
# 运行：在项目根目录 Terminal 里执行  py -m pytest week03/test_d02.py -v
# 通过标准：最后一行是  11 passed, 1 skipped
#
# 先看完 week03/D2-参数化与标记.md，再实现下面 4 个测试函数（函数名别改）。
# 每个函数上方有它自己的需求，不用往上翻。
# 规则：前 3 个函数必须用参数化实现（一个函数多组数据，不许复制函数）；
#       只写请求 + 断言，不写 print、不写 try/except；每个请求加 timeout=10。
#       需要 import 什么自己加（现在只导入了 requests）。

import requests


# TC01 批量验证状态码
#   数据：5 组——200、201、204、404、500
#   操作：每组分别 GET https://httpbin.org/status/<code>
#   预期：每组返回的状态码都等于请求时用的那个 code
#   （用参数化实现，一个函数覆盖这 5 组）
def test_tc01_status_code():
    raise NotImplementedError("TODO")


# TC02 批量验证 JSON 提交回显
#   数据：3 组——(name, score) 分别是 ("pmy", 88)、("lisi", 60)、("wangwu", 0)
#   操作：每组 POST https://httpbin.org/post，提交对应的 JSON 内容
#   预期：每组状态码 200；回显的 name、score 与发送的那一组一致
#   （用参数化实现，一个函数覆盖这 3 组）
def test_tc02_post_json_echo():
    raise NotImplementedError("TODO")


# TC03 批量验证查询参数回显
#   数据：3 组——page 分别是 1、2、99
#   操作：每组 GET https://httpbin.org/get，带查询参数 page
#   预期：每组状态码 200；回显的 page 与发送的一致
#   （用参数化实现，一个函数覆盖这 3 组；注意回显里的类型）
def test_tc03_query_page():
    raise NotImplementedError("TODO")


# TC04 本周跳过的用例
#   操作：函数体保留占位即可（不实现）
#   要求：用 pytest 的跳过标记让这条用例显示为 skipped，跳过原因写：本周不做 DELETE 接口
def test_tc04_delete_skipped():
    raise NotImplementedError("TODO")

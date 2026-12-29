# 第 3 周 · D3：公共 fixture（conftest.py）
# pytest 会自动发现同目录下的 conftest.py，用例里不用 import，
# 直接把 fixture 的名字写成测试函数的参数就行。
#
# 需求：写一个 fixture，名字叫 base_url
#   - 用 @pytest.fixture(scope="session") 装饰
#   - 返回字符串 "https://httpbin.org"（末尾不要带 /）
#   - 需要 import pytest 自己补

import pytest

@pytest.fixture(scope="session")
def base_url():
    return "https://httpbin.org"

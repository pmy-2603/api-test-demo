# 第 3 周 · D4：自定义标记 + pytest.ini（第 3 周收尾）

> 先看这一页（约 10 分钟），今天不改代码逻辑，只做两件事：
> ① 在项目根目录写 `pytest.ini` 注册标记；② 给 4 条核心用例贴 `@pytest.mark.smoke`。

## 1. 为什么要有自己的标记

前面学过两种“挑用例”的办法：

- `-k "404"`：按**用例名**临时筛（命令里写，改起来方便）；
- `@pytest.mark.skip`：这条用例**永远不跑**（写在用例上）。

但实际工作里还有一种需求：**用例都保留、都要能跑，只是按用途分类**。比如：

- **冒烟（smoke）**：最核心的几条，每次改完代码先跑一遍，5 分钟内确认“主流程没断”；
- **回归（regression）**：全量用例，发版前跑；
- **慢用例（slow）**：耗时长，平时不跑，发版前再跑。

这时就用**自定义标记（marker）**：给用例贴一个 `@pytest.mark.xxx` 标签，运行时用 `-m xxx` 只跑带这个标签的用例。

## 2. 自定义标记怎么写

给用例加一行装饰器（位置和 `@pytest.mark.skip` 一样，写在 `def` 上一行）：

```python
@pytest.mark.smoke
def test_demo():
    assert 1 + 1 == 2
```

**但光写不够**：`smoke` 不是 pytest 自带的标记（自带的是 `skip`、`xfail`、`parametrize`），直接写运行会出警告：

```
PytestUnknownMarkWarning: Unknown pytest.mark.smoke - is this a typo?
```

所以要在配置里**注册**它。项目根目录新建 `pytest.ini`（今天已经帮你建好了文件，在仓库根目录）：

```ini
[pytest]
markers =
    smoke: 冒烟用例（核心链路，提交前必跑）
```

格式是 `标记名: 说明`，一行一个；注册后警告就消失了。想要“用了没注册的标记直接报错”，可以运行加 `--strict-markers`，今天先了解。

> `pytest.ini` 放在项目根目录（和 `README.md` 同级），对下面所有子文件夹的用例都生效，不用 `import`。

## 3. 用 `-m` 按标记筛选用例

```bash
# 只跑 smoke 标记的用例
py -m pytest week03 -m smoke -v

# 跑“不是 smoke”的用例（注意引号，别让 shell 把 not 当命令）
py -m pytest week03 -m "not smoke" -v

# 组合：既 smoke 又 slow（实际按需要写）
py -m pytest week03 -m "smoke and slow"
py -m pytest week03 -m "smoke or slow"
```

`-m` 和 `-k` 的区别：`-k` 按名字里的文字匹配，`-m` 按你贴的标记匹配；参数化展开出来的每条用例都会继承函数上的标记。

## 4. 今天写什么

**第一步**：打开仓库根目录的 `pytest.ini`，按注释注册 `smoke` 标记（说明写：`冒烟用例（核心链路，提交前必跑）`）。

**第二步**：给下面 4 条用例各加一行 `@pytest.mark.smoke`（只动这 4 条，其它用例不动）：

| 文件 | 函数 |
|---|---|
| `week03/test_d01.py` | `test_tc01_get_ok` |
| `week03/test_d01.py` | `test_tc02_post_json` |
| `week03/test_d03.py` | `test_tc01_use_base_url` |
| `week03/test_d03.py` | `test_tc02_cookie_name` |

**第三步**：按下面验收。

## 5. 验收

```bash
# 1) 全量回归：23 条用例，22 通过 1 跳过
py -m pytest week03 -q

# 2) 只跑冒烟：4 条全通过，且输出里没有 Unknown pytest.mark 警告
py -m pytest week03 -m smoke -v

# 3) 跑非冒烟：剩下 19 条里 18 通过、1 跳过
py -m pytest week03 -m "not smoke" -q
```

预期结果：

| 命令 | 预期末尾 |
|---|---|
| `py -m pytest week03 -q` | `22 passed, 1 skipped` |
| `py -m pytest week03 -m smoke -v` | `4 passed`，且无警告 |
| `py -m pytest week03 -m "not smoke" -q` | `18 passed, 1 skipped` |

## 6. 第 3 周收尾自检

不看笔记，能回答这 4 个问题就过关：

1. 用例函数名、文件名有什么命名规则？运行 pytest 的命令是什么？
2. `@pytest.mark.parametrize` 和 `@pytest.fixture` 的括号里参数分别从哪来？
3. `fixture` 里 `yield` 前、`yield` 后各放什么？`scope="session"` 是什么意思？
4. `conftest.py` 为什么不用 import？`-k` 和 `-m` 有什么区别？

这一周你的仓库里已经有 **3 个测试模块、23 条用例**（参数化、skip、fixture、conftest 都覆盖）——这就是简历里写的那个接口自动化练习项目。下一周进入 **SQL + Linux**，为测试岗面试里的数据库和日志检索题做准备。

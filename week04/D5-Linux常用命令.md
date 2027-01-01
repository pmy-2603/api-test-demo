# W4D5 Linux 常用命令 + 看日志

约 25 分钟。测试岗 JD 里几乎都写“熟悉 Linux 常用命令”，面试也常问：**“线上报错了，你怎么在 Linux 上看日志定位？”**
今天只学测试最常用的那几条，不铺开讲系统管理。命令不多，关键是**亲手敲一遍**。

## 1. 在 Windows 上怎么敲 Linux 命令

你电脑装了 Git，自带 **Git Bash**（路径大约在 `D:\Git\Git\bin\bash.exe`）。两种方式任选：

- **方式 A（推荐亲手练）**：打开 Git Bash（开始菜单搜 Git Bash），然后：

```bash
cd /c/Users/26036/code/api-test-demo/week04/logs
ls
```

  路径里的 `C:` 在 Git Bash 里写成 `/c/`。
- **方式 B**：直接在 `week04/d05.py` 里填命令，`py week04/d05.py` 和 `py week04/check_d05.py` 会自动调用 Git Bash 执行并显示结果，不用手动开窗口。

今天 10 道题都在 `week04/logs` 目录下执行，里面有 `app.log`（30 行服务日志）、`access.log`（访问日志）、`error.log`（只含 ERROR/WARN 行）。

## 2. 目录与查看文件

```bash
ls                  # 列出当前目录下的文件
ls -l               # 详细列表（权限、大小、时间）
cd 目录名            # 进入目录；cd .. 返回上一层；cd - 回上次目录
pwd                 # 显示当前所在路径
cat 文件名           # 把整个文件打印出来
head -n 5 文件名     # 只看前 5 行（-n 可以省略写成 head -5）
tail -n 3 文件名     # 只看最后 3 行
tail -f 文件名       # 实时跟踪文件新增内容（看日志最常用，Ctrl+C 退出）
wc -l 文件名         # 统计行数
```

`tail -f app.log` 是查日志的核心：服务一边写日志，你一边盯着最新几行。

## 3. grep：在文件里搜内容

```bash
grep "ERROR" app.log        # 打印包含 ERROR 的行
grep -n "ERROR" app.log     # 同时显示行号（-n = number），方便定位第几行
grep -c "ERROR" app.log     # 只统计匹配的行数（-c = count）
grep -i "timeout" app.log   # 忽略大小写（-i = ignore case），Timeout/timeout 都能搜到
grep -v "INFO" app.log      # 反向匹配：打印“不包含 INFO”的行（-v = invert）
```

| 参数 | 作用 |
|---|---|
| `-n` | 显示行号 |
| `-c` | 只输出匹配行数，不输出内容 |
| `-i` | 忽略大小写 |
| `-v` | 反选（不匹配的行） |

记住这五个，日常看日志够用。

## 4. 管道 `|`：把前一个命令的输出交给后一个命令

`|` 左边命令的输出，直接当作右边命令的输入：

```bash
grep "status=500" app.log | wc -l    # 先筛出 500 的行，再数有几行
```

等价于先 `grep` 得到一堆行，再交给 `wc -l` 数行数。`grep -c` 也能数，但管道组合更灵活，比如以后还会写 `grep ... | tail -20`（只看最后 20 条）、`grep ... | sort` 等。

## 5. 查进程和端口（了解 + 知道 Windows 对应写法）

服务器上常用来确认“服务活着没、端口被谁占了”：

```bash
ps -ef | grep java          # 查 java 进程（ps 列出所有进程，grep 筛）
netstat -tunlp | grep 8080  # 查 8080 端口被哪个进程占用（有的系统用 ss -tunlp）
kill -9 进程号               # 强行结束某个进程
```

Windows 上等价命令（在你现在的 PowerShell 里就能用）：

```powershell
tasklist | findstr java     # 等价 ps | grep
netstat -ano | findstr :8080
```

面试被问到能说出来即可，今天不要求练这两条。

## 6. 实际怎么用日志查 bug（面试要能说出的流程）

1. 先看**报错关键字**：`grep -n "ERROR" app.log`，知道有哪几条、在第几行；
2. 看**数量**判断影响面：`grep -c "status=500" app.log`，是偶发还是批量；
3. 用行号看**上下文**：`grep -n` 找到行号后，用 `head -n 行号` 或 `sed -n '起,止p'` 看前后几行，找同一时间的关联日志（例如 09:03:22 的 500 紧跟 NullPointerException）；
4. 用 `grep -i` 搜关键词（timeout、deadlock、expired…）发现隐藏问题；
5. 用 `gerp ... | wc -l` 或 `| tail` 统计、看最近几条；
6. 边看边记：**报错时间、请求 URL/状态码、异常类型、行号**，这就是提单（bug 报告）要写的信息。

## 7. 今天的 10 题（在 `week04/d05.py` 里填命令）

| 题 | 要求 | 考什么 |
|---|---|---|
| c1 | 列出 logs 目录下的文件 | `ls` |
| c2 | 看 app.log 前 5 行 | `head` |
| c3 | 看 app.log 最后 3 行 | `tail` |
| c4 | 统计 app.log 总行数 | `wc -l` |
| c5 | 查出所有含 ERROR 的行 | `grep` |
| c6 | 统计含 ERROR 的行数 | `grep` 计数参数 |
| c7 | 含 ERROR 的行 + 行号 | `grep` 行号参数 |
| c8 | 不区分大小写搜 timeout | `grep` 忽略大小写 |
| c9 | 不包含 INFO 的行 | `grep` 反选 |
| c10 | 含 status=500 的行数 | 管道 + `wc -l` |

每格只写**一条命令本身**（如 `ls`、`head -n 5 app.log`），不要带提示符 `$`，不要写 `cd ...`（脚本已经在你 `logs` 目录下执行了）。

## 8. 验收

```bash
py week04/d05.py          # 看每条命令输出对不对
py week04/check_d05.py    # 目标 10/10 全 PASS
```

## 9. 视频（可选）

黑马程序员新版 Linux（BV1n84y1i7td）与今天的知识点完全对得上，只看这几集：

| 集数 | 标题 | 对应内容 | 链接 |
|---|---|---|---|
| P21 | 第二章-11-grep-wc-管道符 | c5–c10（重点） | https://www.bilibili.com/video/BV1n84y1i7td?p=21 |
| P22 | 第二章-12-echo-tail-重定向符 | c2、c3、c8（重点） | https://www.bilibili.com/video/BV1n84y1i7td?p=22 |
| P13 | 第二章-03-ls命令入门 | c1 | https://www.bilibili.com/video/BV1n84y1i7td?p=13 |
| P15 | 第二章-05-cd-pwd命令 | 进入目录 | https://www.bilibili.com/video/BV1n84y1i7td?p=15 |
| P18 | 第二章-08-touch-cat-more-命令 | 查看文件 | https://www.bilibili.com/video/BV1n84y1i7td?p=18 |

优先看 **P21、P22**（约 34 分钟），P13/P15/P18 不熟再看；P1–P10 是系统介绍、虚拟机安装，**跳过**。
另一套备选：【GeekHour】30分钟Linux入门教程 BV1cq421w72c（单个视频 36 分钟，讲得快，含虚拟机安装和 vi，可跳到常用命令部分看）。

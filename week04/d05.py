"""W4D5 Linux 常用命令 + 看日志：10 题。

做法：
1. 看 week04/D5-Linux常用命令.md；
2. 把每条要用的 Linux 命令填到 COMMANDS 对应的空字符串里（只写命令本身，不用写提示符 $）；
3. 运行 py week04/d05.py 看每条命令的输出；
4. 运行 py week04/check_d05.py 验收，目标 10/10 全 PASS。

所有命令都在 week04/logs 目录下执行（logs 里有 app.log、access.log、error.log）。
脚本会自动调用本机的 Git Bash 来跑命令，不需要你手动开 Git Bash；
想亲手敲的话，打开 Git Bash 后先执行：
    cd /c/Users/26036/code/api-test-demo/week04/logs
"""

import shutil
import subprocess
from pathlib import Path

LOGS = Path(__file__).with_name("logs")

COMMANDS = {
    "c1": "ls",  # 列出当前目录（logs）下有哪些文件
    "c2": "head -5 app.log",  # 查看 app.log 的前 5 行
    "c3": "tail -3 app.log",  # 查看 app.log 的最后 3 行
    "c4": "wc -l app.log",  # 统计 app.log 一共有多少行
    "c5": "grep 'ERROR' app.log ",  # 查出 app.log 里所有包含 ERROR 的行
    "c6": "grep -c 'ERROR' app.log",  # 统计 app.log 里包含 ERROR 的行数
    "c7": "grep -n 'ERROR' app.log",  # 查出包含 ERROR 的行，并在每行前面显示行号
    "c8": "grep -i 'timeout' app.log",  # 不区分大小写，查出包含 timeout 的行
    "c9": "grep -v 'INFO' app.log",  # 查出 app.log 里所有“不包含 INFO”的行
    "c10": "grep 'status=500' app.log|wc -l",  # 统计 app.log 里包含 status=500 的行数（用管道配合 wc）
}


def find_bash():
    """找到本机的 bash：优先 PATH 里的，其次从 git 安装目录推。"""
    candidates = []
    found = shutil.which("bash")
    if found:
        candidates.append(found)
    git = shutil.which("git")
    if git:
        root = Path(git).resolve().parent.parent
        candidates += [str(root / "bin" / "bash.exe"), str(root / "usr" / "bin" / "bash.exe")]
    candidates += [
        r"C:\Program Files\Git\bin\bash.exe",
        r"C:\Program Files\Git\usr\bin\bash.exe",
        r"D:\Git\Git\bin\bash.exe",
    ]
    for c in candidates:
        if Path(c).exists():
            return c
    return None


def run_command(command):
    bash = find_bash()
    if not bash:
        raise RuntimeError("找不到 bash，请确认已安装 Git for Windows")
    proc = subprocess.run(
        [bash, "-c", command],
        cwd=LOGS,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=20,
    )
    if proc.returncode != 0 and not proc.stdout.strip():
        raise RuntimeError(f"命令执行失败（退出码 {proc.returncode}）：{proc.stderr.strip()}")
    return proc.stdout.rstrip("\n")


def main():
    for key, cmd in COMMANDS.items():
        print(f"--- {key} ---")
        if not cmd.strip():
            print("  TODO：还没写")
            continue
        try:
            out = run_command(cmd)
        except Exception as e:
            print("  命令出错：", e)
            continue
        print(out if out else "（没有输出）")


if __name__ == "__main__":
    main()

"""W4D5 验收脚本：检查 week04/d05.py 里的 10 条 Linux 命令。

运行：py week04/check_d05.py
目标：10/10 全 PASS

做法：把你的命令和参考答案都在 week04/logs 下用 bash 跑一遍，比较输出。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from d05 import COMMANDS, run_command  # noqa: E402

REF = {
    "c1": "ls",
    "c2": "head -n 5 app.log",
    "c3": "tail -n 3 app.log",
    "c4": "wc -l app.log",
    "c5": 'grep "ERROR" app.log',
    "c6": 'grep -c "ERROR" app.log',
    "c7": 'grep -n "ERROR" app.log',
    "c8": 'grep -i "timeout" app.log',
    "c9": 'grep -v "INFO" app.log',
    "c10": 'grep "status=500" app.log | wc -l',
}

# c1 只比较文件集合，不管顺序
SORT_LINES = {"c1"}


def normalize(text, sort_lines=False):
    lines = [ln.rstrip() for ln in text.replace("\r\n", "\n").split("\n") if ln.strip()]
    return sorted(lines) if sort_lines else lines


def main():
    passed = 0
    for key, ref_cmd in REF.items():
        cmd = COMMANDS.get(key, "").strip()
        if not cmd:
            print(f"{key}: TODO")
            continue
        try:
            got = normalize(run_command(cmd), key in SORT_LINES)
        except Exception as e:
            print(f"{key}: FAIL（命令报错：{e}）")
            continue
        exp = normalize(run_command(ref_cmd), key in SORT_LINES)
        if got == exp:
            print(f"{key}: PASS")
            passed += 1
            continue
        print(f"{key}: FAIL")
        print(f"    你的输出（前 5 行）：{got[:5]} 共 {len(got)} 行")
        print(f"    期望输出（前 5 行）：{exp[:5]} 共 {len(exp)} 行")
    print(f"\n{passed}/{len(REF)} 全 PASS" if passed == len(REF) else f"\n{passed}/{len(REF)}，还有没过的")


if __name__ == "__main__":
    main()

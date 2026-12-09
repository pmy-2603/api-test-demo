"""
第 1 周自检脚本 —— 你不用改这个文件，直接运行：

    py week01/check.py

它会跑一遍你的 analyze.py，然后拿结果跟标准答案比对。

注意：这个文件里读 CSV 故意用了最笨的 split(",")，
就是为了不提前把 csv 模块的写法告诉你。你的 analyze.py 该怎么写，
去看 Python 教程里的"文件读写"那一章。
"""

import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUMMARY = os.path.join(ROOT, "data", "summary.csv")

# 标准答案（按 data/students.csv 算出来的）
EXPECTED = {
    "计科2301": ("3", "85.00", "81.33", "83.33"),
    "计科2302": ("4", "82.00", "85.00", "80.25"),
    "软件2301": ("4", "85.00", "81.25", "85.50"),
}
EXPECTED_VALID = 11
EXPECTED_SKIP = 1
EXPECTED_TOP_NAME = "赵敏"
EXPECTED_TOP_SUM = 278.0

ok_count = 0
fail_count = 0


def ok(msg):
    global ok_count
    ok_count += 1
    print("  [PASS] " + msg)


def bad(msg):
    global fail_count
    fail_count += 1
    print("  [FAIL] " + msg)


def read_text_any(path):
    for enc in ("utf-8-sig", "utf-8", "gbk"):
        try:
            with open(path, "r", encoding=enc) as f:
                return f.read()
        except UnicodeDecodeError:
            continue
    return None


def main():
    print("=" * 56)
    print("check.py  开始检查 week01/analyze.py")
    print("=" * 56)

    target = os.path.join(ROOT, "week01", "analyze.py")
    if not os.path.exists(target):
        print("找不到 week01/analyze.py")
        return 1

    if os.path.exists(SUMMARY):
        os.remove(SUMMARY)

    print("\n[1] 运行 analyze.py ...")
    proc = subprocess.run(
        [sys.executable, target],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    out = (proc.stdout or "") + (proc.stderr or "")

    if proc.returncode != 0:
        bad("analyze.py 报错退出了，先把下面的错误解决掉")
        print("\n----- 报错信息 -----")
        print(out.strip()[-1500:])
        print("--------------------")
        return 1
    ok("analyze.py 正常退出")

    print("\n[2] 检查屏幕输出 ...")
    lines = proc.stdout or ""
    if re.search(r"有效记录\s*[:：]\s*11\b", lines):
        ok("有效记录数正确（%d）" % EXPECTED_VALID)
    else:
        bad("屏幕输出里找不到 有效记录：11 条")

    if re.search(r"跳过\s*[:：]\s*1\b", lines):
        ok("跳过行数正确（%d）" % EXPECTED_SKIP)
    else:
        bad("屏幕输出里找不到 跳过：1 条")

    if re.search(r"总分最高\s*[:：]\s*赵敏.*?278", lines):
        ok("总分最高的人正确（%s, %s）" % (EXPECTED_TOP_NAME, EXPECTED_TOP_SUM))
    else:
        bad("屏幕输出里找不到 总分最高：赵敏 278")

    print("\n[3] 检查 data/summary.csv ...")
    if not os.path.exists(SUMMARY):
        bad("没有生成 data/summary.csv")
        summary()
        return fail_count
    ok("summary.csv 已生成")

    text = read_text_any(SUMMARY)
    if text is None:
        bad("summary.csv 编码读不出来，检查 encoding 参数")
        summary()
        return fail_count

    rows = [r.strip() for r in text.splitlines() if r.strip()]
    header = rows[0].split(",") if rows else []
    want_header = ["班级", "人数", "语文均分", "数学均分", "英语均分"]
    if header == want_header:
        ok("表头正确")
    else:
        bad("表头不对，应为 %s，实际 %s" % (",".join(want_header), ",".join(header)))

    body = [r.split(",") for r in rows[1:]]
    names = [r[0] for r in body if r]
    if names == list(EXPECTED.keys()):
        ok("班级行数和排序正确")
    else:
        bad("班级行/排序不对，应为 %s，实际 %s" % (list(EXPECTED.keys()), names))

    for row in body:
        if not row:
            continue
        name = row[0]
        want = EXPECTED.get(name)
        if want is None:
            bad("多出一行未知班级：%s" % name)
            continue
        got = tuple(x.strip() for x in row[1:])
        if got == want:
            ok("%s 统计正确" % name)
        else:
            bad("%s 统计不对：应为 %s，实际 %s" % (name, want, got))

    summary()
    return fail_count


def summary():
    print("\n" + "=" * 56)
    if fail_count == 0:
        print("全部通过（%d 项）。第 1 周过关，去写 300 字笔记然后 commit。" % ok_count)
    else:
        print("通过 %d 项，失败 %d 项。修完再跑一次。" % (ok_count, fail_count))
    print("=" * 56)


if __name__ == "__main__":
    sys.exit(0 if main() == 0 else 1)

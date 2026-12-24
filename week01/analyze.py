"""
第 1 周任务：学生成绩统计

运行方式（在项目根目录 api-test-demo 下执行）：
    py week01/analyze.py

写完以后自检：
    py week01/check.py

要求见 week01/TASK.md。下面的函数架子你可以随便改，
函数名和结构只是给你一个抓手，不是硬要求。
"""

DATA_PATH = "data/students.csv"
OUT_PATH = "data/summary.csv"


def load_rows(path):
    """读 CSV，返回一个列表，每个元素是一行数据（字典或元组你自己定）。

    TODO:
      1. 用 with open(...) 打开文件，注意加 encoding 参数（Windows 上默认编码不是 utf-8）
      2. 第一行是表头，要单独处理，别当成数据
      3. 分数是空的行算无效行，跳过并计数
    """
    rows = []
    skipped = 0
    with open(path, "r", encoding="utf-8-sig") as f:
        lines = f.readlines()
    for line in lines[1:]:
        parts = line.strip().split(",")
        if parts[5] == "":
            skipped += 1
            continue
        row = {"学号": parts[0],"姓名": parts[1],"班级": parts[2],"语文": int(parts[3]),"数学": int(parts[4]),"英语": int(parts[5])}
        rows.append(row)
    return rows, skipped
def calc(rows):
    """算出四样东西，返回出去。

    TODO:
      1. 有效行数、跳过行数
      2. 每个班的人数
      3. 每个班三科平均分（保留两位小数）
      4. 总分最高的那个人
    """
    stats = {}
    for row in rows:
        c = row["班级"]
        if c  in stats:
            stats[c]["人数"] += 1
            stats[c]["语文"] += row["语文"]
            stats[c]["英语"] += row["英语"]
            stats[c]["数学"] += row["数学"]
        else:
             stats[c] = {
            "人数": 1,
            "语文": row["语文"],
            "数学": row["数学"],
            "英语": row["英语"],
            }
    for c in stats:
        d = stats[c]
        print(f"{c},语文：{d['语文'] / d['人数']:.2f} "
              f"数学：{d['数学'] / d['人数']:.2f} "
              f"英语：{d['英语'] / d['人数']:.2f}")
    best_total = 0
    best_name = None
    for row in rows:
        total = row["语文"]+row["英语"]+row["数学"]
        if total > best_total:
            best_total = total
            best_name = row["姓名"]
    print(f"分数最高的人：{best_name},分数：{best_total}")
    return stats,best_name,best_total


def save(stats, path):
    """把班级统计写成 CSV。

    TODO:
      表头固定为：班级,人数,语文均分,数学均分,英语均分
      按班级名排序后逐行写入
      写文件时用 encoding="utf-8-sig"，这样用 Excel 打开中文不乱码
    """
    with open(path, "w", encoding="utf-8-sig") as f:
        f.write("班级,人数,语文均分,数学均分,英语均分\n")
        for c in sorted(stats):
            d = stats[c]
            f.write(f"{c},{d['人数']},{d['语文'] / d['人数']:.2f},"
                    f"{d['数学'] / d['人数']:.2f},"
                    f"{d['英语'] / d['人数']:.2f}\n")


def main():
    # rows = load_rows(DATA_PATH)
    # 1. 调 calc 拿到统计结果
    # 2. 打印三行（格式见 TASK.md），数字必须对得上
    # 3. 调 save 写出 summary.csv
    rows, skipped = load_rows(DATA_PATH)
    print(len(rows), skipped)
    print(rows[0])
    stats, best_name, best_total = calc(rows)
    save(stats, OUT_PATH)
    print(f"有效记录：{len(rows)} 条")
    print(f"跳过：{skipped} 条")
    print(f"总分最高：{best_name} {best_total}")


if __name__ == "__main__":
    main()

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
    pass


def calc(rows):
    """算出四样东西，返回出去。

    TODO:
      1. 有效行数、跳过行数
      2. 每个班的人数
      3. 每个班三科平均分（保留两位小数）
      4. 总分最高的那个人
    """
    pass


def save(rows_summary, path):
    """把班级统计写成 CSV。

    TODO:
      表头固定为：班级,人数,语文均分,数学均分,英语均分
      按班级名排序后逐行写入
      写文件时用 encoding="utf-8-sig"，这样用 Excel 打开中文不乱码
    """
    pass


def main():
    rows = load_rows(DATA_PATH)
    # 1. 调 calc 拿到统计结果
    # 2. 打印三行（格式见 TASK.md），数字必须对得上
    # 3. 调 save 写出 summary.csv
    pass


if __name__ == "__main__":
    main()

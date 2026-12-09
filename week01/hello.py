"""第 0 天：确认环境能用。跑通这个文件就说明 Python 装好了。"""

import platform
import sys

print("Python 版本:", sys.version.split()[0])
print("解释器路径:", sys.executable)
print("操作系统:", platform.system(), platform.release())

total = 0
for i in range(1, 101):
    total = total + i

print("1 加到 100 =", total)
print("环境 OK")

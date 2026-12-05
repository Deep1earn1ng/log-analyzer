# -*- coding: utf-8 -*-
"""日志分析：统计级别、异常类型、慢请求"""
import argparse
import re
from collections import Counter

LEVEL_RE = re.compile(r"\b(ERROR|WARN|INFO|DEBUG)\b")
EXC_RE = re.compile(r"([A-Za-z_][A-Za-z0-9_.]*(?:Exception|Error))")
COST_RE = re.compile(r"(GET|POST|PUT|DELETE)\s+(\S+).*?(\d+)\s*ms")


def analyze(path, top=5):
    levels = Counter()
    exceptions = Counter()
    slow = []

    with open(path, encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    for line in lines:
        m = LEVEL_RE.search(line)
        if m:
            levels[m.group(1)] += 1

        for exc in EXC_RE.findall(line):
            exceptions[exc] += 1

        c = COST_RE.search(line)
        if c:
            method, url, ms = c.group(1), c.group(2), int(c.group(3))
            slow.append((ms, method, url))

    slow.sort(reverse=True)

    print("总行数:", len(lines))
    print("ERROR:", levels.get("ERROR", 0), " WARN:", levels.get("WARN", 0), " INFO:", levels.get("INFO", 0))

    if exceptions:
        print("\nTop %d 异常:" % top)
        for name, cnt in exceptions.most_common(top):
            print("  %s x%d" % (name, cnt))

    if slow:
        print("\n最慢请求:")
        for ms, method, url in slow[:top]:
            print("  %s %s 耗时 %dms" % (method, url, ms))

    total = len(lines) or 1
    print("\n错误行占比: %.2f%%" % (levels.get("ERROR", 0) / total * 100))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True)
    parser.add_argument("--top", type=int, default=5)
    parser.add_argument("--pattern", default="ERROR")
    args = parser.parse_args()
    analyze(args.file, args.top)


if __name__ == "__main__":
    main()

"""离线核对 OQ-01 的 N3 向量装载对照。输入版本见 sources/n3-load-step.md。"""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

SHA256 = "7d735d45f33d5c05cdcb81e07e6d4d2cc8da25257bf8f025ded13b1f1ab7da6c"


def check(path):
    raw = path.read_bytes()
    if len(raw) != 307662 or hashlib.sha256(raw).hexdigest() != SHA256:
        raise ValueError("输入与固定的 N3 试验表不符，请检查版本及换行符")
    forms = set()
    counts = Counter()
    for line, data in enumerate(raw.splitlines(), 1):
        row = json.loads(data)
        if row["test"] != "load":
            continue
        cells = row["encoding"].split()
        if len(cells) != 3:
            continue
        first, _, last = (int(cell, 16) for cell in cells)
        high = last & 1023
        if high >= 512:
            high -= 1024
        delta = high * 64 + ((first >> 1) & 3) * 16
        if row["step"] != delta % (1 << 32):
            raise ValueError(f"第 {line} 行指针变化不符")
        if len(row["memory"]) != 16 or row["memory"] != row["loaded"]:
            raise ValueError(f"第 {line} 行向量读回不符")
        forms.add(row["encoding"])
        counts[delta] += 1
    if len(forms) != 44 or counts != {-320: 20, -256: 40, -64: 1, 32: 1, 64: 35, 128: 4}:
        raise ValueError("样本覆盖或步长分布不符")
    print(f"PASS: {len(forms)} 种编码，{sum(counts.values())} 次装载。步长：{dict(sorted(counts.items()))}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("samples", type=Path)
    check(parser.parse_args().samples)

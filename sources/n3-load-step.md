# OQ-01 对照样本：N3 三单元向量装载的指针步长

## 来源及适用范围

社区硬件记录来自 DJI Goggles N3 `01.00.0900`。XC DSP Toolbox 在 [e090f68](https://github.com/MangoLambda/xc-dsp-toolbox/commit/e090f689015fd483055f15d62ff01e32e0d608c0) 发布了过滤后的试验记录。本次固定到 [168fdb5](https://github.com/MangoLambda/xc-dsp-toolbox/commit/168fdb5bdfa47b044ca59e036aa7164e3c58f459)，用[覆盖表](https://github.com/MangoLambda/xc-dsp-toolbox/blob/168fdb5bdfa47b044ca59e036aa7164e3c58f459/findings/n3/coverage-4314.csv)核对下述 44 种编码均有单独观察（`standalone`）。本次只复算已有记录，不计入本库 G3 的实测或解码覆盖率。

输入为 [findings/n3/receiver-trials.jsonl](https://github.com/MangoLambda/xc-dsp-toolbox/blob/168fdb5bdfa47b044ca59e036aa7164e3c58f459/findings/n3/receiver-trials.jsonl)，原始文件 307662 字节，SHA-256 为 `7d735d45f33d5c05cdcb81e07e6d4d2cc8da25257bf8f025ded13b1f1ab7da6c`。定位使用从 1 起的 JSONL 行号。公开记录没有固件文件偏移、核内 VA 或装载 VA，不能据此定位 G3 的程序地址。

## 只改变编码尾单元的对照

下表每项由三个 16 位单元组成。步长以字节计，取观测字段 `step` 的有符号低 32 位。

| JSONL 行号 | 前两个单元 | 第三个单元 | 指针变化 |
|---|---|---|---|
| 28 / 41 | `E740 C020` | `3801` / `3BFF` | +64 / −64 |
| 51 / 58 | `E740 4000` | `3801` / `3802` | +64 / +128 |
| 57 | `E755 4000` | `3800` | +32 |

在全部 590 条记录中只选 `test=load` 且编码恰含三个单元的行。101 次读回的 16 个 32 位字均与各自的输入行逐字相等。对这 44 种编码，按首单元 `H` 和尾单元 `T` 复算，`64 × sign_extend_10(T[9:0]) + 16 × H[2:1]` 与 101 次指针变化全部相符。只用尾单元的有符号低十位乘 64 会漏掉第 57 行。该行是本组唯一 `H[2:1]` 非零的样本，无法单靠它独立验证这两个比特的全部取值。

## 离线复核

按上述固定版本保存原始 JSONL 文件，保留 LF 换行。在仓库根目录运行：

```sh
python3 tools/check_n3_load_step.py /path/to/receiver-trials.jsonl
```

脚本校验输入摘要，再按实测值比对，无需 `predicted` 字段。六个步长的次数为 −320（20）、−256（40）、−64（1）、+32（1）、+64（35）、+128（4）。

## G3 证据边界

`[未决]` `UNRESOLVED`：上述对照没有覆盖 G3 或并发包中多个槽位争用尾单元的情形。后续先从 G3 已有离线材料中核对完整编码及包边界，再比对同一次装载的输入行、目的向量和指针前后值。单独出现 `38xx` 或 `3Bxx` 不足以给该槽位标注步长。

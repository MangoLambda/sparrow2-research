# Credits & Upstream References / 致谢与上游来源

Hardware facts (addresses, bit positions, clock rates, and mathematical formulas) documented in this repository are re-expressed independently in our clean-room YAML definitions, SVD, C99 headers, and notes. We gratefully credit the open-source projects and researchers whose public work enabled cross-verification, bug fixes, and firmware comparisons.

本仓库对涉及的硬件事实以洁净室 YAML、SVD、C99 头文件与文档形式独立重写。特此向以下提供交叉验证、缺陷纠偏与跨版本锚点参考的开源项目和研究者致谢：

| Project / Author | Upstream License | What Was Cross-Referenced / Credited |
|---|---|---|
| **[`LAP87/OpenDJI`](https://github.com/LAP87/OpenDJI)** | `MIT` | LK-mode bringup methodology, initial Sparrow2 UART/USB tooling, and `cases/g3-s2-20261207/repo/OpenDJI/sdr/sparrow2_lk_dump.py` (retains upstream MIT license). |
| **`earlynerd`** & **`yi5 / 0x796935`** via **`OpenOFDM`** / **[`fpvdangy/dji-goggles-3-dangy-ofdm`](https://github.com/fpvdangy/dji-goggles-3-dangy-ofdm)** | `AGPL-3.0` (`fw/ant4/hook/l1c/rfic.c`: SPDX `MIT`) | On-chip AFE `0x48058000` (247 MHz PLL, global bias gates `+0x200/+0x204`, 4× RX ADC `+0x1000`, 4× TX DAC `+0x1400`), `PMU_AFE_HANDSHAKE` (`0x40004028`), `122.88 MHz` baseband tick, CEVA-XC CPM registers (`PDMA`/`DDMA`/`PWR_MODE 0x250`), RFC `0x3xxxxxxx` timed strobe opcodes, RXDFE `desc[+0x18].bit3` ChFIR bypass, `0x500130F0/F4` per-lane RXDFE reset, `0x5200C82C/834/838/868/86C/870` live RF GPIO & `0x5200CC18/CC38` RFC init clears, `0x52080010` TXDFE IRQ mask, wideband RX LPF override (`0x00014000` / `cap=0x74`), and Band-4 FEM Bank 1 (`0x5200C814`: `0x4B` ON vs `0xD8` BYPASS). *(Sparrow2/DSP work by `earlynerd`; E3T demodulator by `yi5 / 0x796935`, building on OpenDJI.)* |
| **[`fpvdangy`](https://github.com/fpvdangy/dji-goggles-3-dangy-ofdm)** | `AGPL-3.0` | Issue `#10` review catching the `+10 MHz` IF bug in `s2_aju2449_calc_pll()` (true stock behavior is zero-IF `VCO = LO`), the `S2_AJU2449_FREQ_FPV_R8_KHZ` typo (`5865 -> 5917 MHz`), and prompting G3 `01.00.1300` verification of Pinmux `0x40005084/5088` and the `0x20000130` FEM table. |
| **[`tinkerglass-org/tinkerglass`](https://github.com/tinkerglass-org/tinkerglass)** & **[`tinkerglass-org/tinkerglass-mod-analog`](https://github.com/tinkerglass-org/tinkerglass-mod-analog)** (PR #84) | `AGPL-3.0` | `01.00.1600` AP/L1C symbol anchors in [`firmware-matrix/g3-1300-vs-1600.yaml`](firmware-matrix/g3-1300-vs-1600.yaml) and `0x73280000` safe ring reference. |
| **[`bkleiner/tinkerglass-mod-fpvos`](https://github.com/bkleiner/tinkerglass-mod-fpvos)** | `AGPL-3.0` | Cross-check reference for Goggles 3 Band-4 FEM Bank 1 (`0x5200C814`: `0x4B` all ON vs `0xD8` all bypassed). |
| **[`E420Z/Dji-N3-G3-ceva-x-dsp-sdk-asm-dsm`](https://github.com/E420Z/Dji-N3-G3-ceva-x-dsp-sdk-asm-dsm)** | `AGPL-3.0` | CEVA-X/XC PMEM/DMEM layout, dual 512-bit vector unit description, and L1OS Task 0 entry (`0x733F0D9C = 0x3E92`) cross-reference. |
| **[`AndriiShramko/shramko-analog-fpv-link`](https://github.com/AndriiShramko/shramko-analog-fpv-link)** | `AGPL-3.0` | Goggles 3 `01.00.1400`/`01.00.1600` scan-slot (`0x00040A00` / `0x00050856`) and 2× dump-rate diagnostics (`#36`, PR `#191`), plus license & provenance review (`#290`). |
| **[`mojavemesa-lgtm/free-visor`](https://github.com/mojavemesa-lgtm/free-visor)** | `MIT` (`sim/`: `GPL-3.0-or-later`) | Referenced read-only in [`sources/2026-12-08/free-visor/REPORT.md`](sources/2026-12-08/free-visor/REPORT.md); source audit tarball removed from this repository. |

## Provenance Tags Used in YAML Definitions

- `own_hw_probe_g3_1300`: Measured directly via live read/write probes on the author's DJI Goggles 3 (`01.00.1300` / `10.00.59.40`).
- `own_disasm_g3_1300`: Verified directly by static disassembly of Goggles 3 `01.00.1300` plaintext RAM captures.
- `ref: <source>`: Cross-referenced from the named public open-source project above (with exact attribution in this file).

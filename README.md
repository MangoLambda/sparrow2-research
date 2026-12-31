# Sparrow2 共享研究库

面向 DJI Goggles 3 `e3t_zv902 / 10.00.59.40` 的固件与启动链研究。这里保存可定位的样本、文本证据、离线分析和交接材料，供后续研究持续读取和回写。**资料已入库不代表整个 Sparrow2 已经还原。** 现已公开作为 Sparrow2 (S2) 通用芯片架构、CMSIS-SVD 与 C99 头文件研究参考仓库，原创内容采用 **[MIT 协议](LICENSE)**，许可边界与来源声明见 **[NOTICE](NOTICE)**，社区致谢见 **[CREDITS.md](CREDITS.md)**，欢迎协作（见 [CONTRIBUTING.md](CONTRIBUTING.md)）。

## 新聊天从这里读

1. [AGENTS.md](AGENTS.md)：操作边界与证据规则。
2. [STATUS.md](STATUS.md)：当前有效结论、缺口及本轮分析完成边界。
3. [Sparrow2 通用 SoC 参考手册](docs/README.md) 与 [芯片级未决项路线图](docs/roadmap/open-questions.md)：按硬件子系统归档的净室 SoC 架构文档与 OQ-01~OQ-14 台账。
4. [材料索引](materials/INDEX.md)：样本、报告、函数、反汇编、脚本与路径映射。
5. [启动链总图](cases/g3-s2-20261207/analysis/bootchain.md) 和 [LK完整TBB/链装分析](cases/g3-s2-20261207/analysis/lk.md)。
6. [DSP后续：装载与写入链](cases/g3-s2-20261207/analysis/dsp-followup/write-chain.md)，再读 [scatter目的区](cases/g3-s2-20261207/analysis/dsp-followup/scatter-destinations.md) 与 [AP/CP/SCP排查](cases/g3-s2-20261207/analysis/dsp-followup/dsp-startup.md)。
7. [dump配置参数与完成描述](cases/g3-s2-20261207/analysis/dsp-followup/dump-command-parameters.md)：本样本配置子命令0x82、目标/长度字段、20B软件发送体。
8. [TASKS.md](TASKS.md)：按证据依赖排序的后续任务。

首个推荐任务：沿L1C逻辑发送通道 `0x14` 的20B完成体（消息ID `0x542`）定位CP端消费者，反向追写侧子命令 `0x82` 的生产者和 `0x73052980` 的注册/调用边。本轮已纠正旧任务的0x81误标，并恢复Q+4目标/Q+8长度；采集当时实参仍未决，不能由默认地址或合成测试宣布发生覆盖。

## 内容组织

- `docs/`：Sparrow2 通用 SoC 净室硬件架构参考手册与 OQ-01~OQ-14 未决项路线图（`[docs/README.md](docs/README.md)`），单一真相源 YAML 位于 `docs/registers/`。
- `svd/` & `include/sparrow2/`：由 `tools/gen_hw_defs.py` 自动生成的 ARM CMSIS-SVD v1.3 (`svd/sparrow2.svd`，可直接导入 Ghidra/IDA) 与零依赖 C99 头文件 (`include/sparrow2/sparrow2.h`)。
- `firmware-matrix/`：跨固件/跨机型符号与硬件平台对照表（[`g3-1300-vs-1600.yaml`](firmware-matrix/g3-1300-vs-1600.yaml) 与多平台总表 [`platforms.yaml`](firmware-matrix/platforms.yaml)，覆盖 G3 / N3 / O4 天空端 / RC Plus 2）。
- `CONTRIBUTING.md`：中英双语贡献指南与 `OQ-01..OQ-14` 社区协作课题。
- `.github/workflows/ci.yml`：CI 自动校验（完整性、洁净室规则、SVD XML、YAML/生成物零漂移与 C99 `-Werror` 编译单测）。
- `LICENSE` / `NOTICE` / `CREDITS.md`：MIT 协议、许可范围与无未公开文档声明、以及上游开源项目与作者致谢。
- `cases/g3-s2-20261207/`：本机样本证据与分析文本；其中 `artifacts/**/*.bin` 与 `*_scatter/*.bin` 二进制已通过 `.gitignore` 排除出公开 Git（仅作者本地保留离线复核副本，仓库保留 SHA-256 清单）。
- `_snapshots/` 与 `sources/**/*.tar.gz`（**`.gitignore` 本地保留、公开 Git 已排除**）：六个库存原厂 `IM*H` 容器及第三方源码归档仅作者本地留存，公开仓库仅保留 SHA-256 清单与原创审计报告。
- `materials/`：SHA-256、原工作区路径→仓库路径、文本分片索引、排除说明。
- `sessions/`：发布与研究交接、失败尝试和修订依据。
- `sources/community.md`：社区PR/fork/分支固定清单、版本冲突及逐主题对照；覆盖缺口明确登记。
- `tools/`：可在克隆后运行的完整性检查、净室文档自检（`check_docs_cleanroom.py`）与文本索引工具。

## 复核

仅检查库内材料，Python标准库即可：

```sh
python3 tools/verify_export.py
python3 tools/check_docs_cleanroom.py
```

可选：[OQ-01 的 N3 向量装载对照](sources/n3-load-step.md)使用本地保存的公开测量表，脚本只读文件，无需固件或设备。

```sh
python3 tools/check_n3_load_step.py /path/to/receiver-trials.jsonl
```

进一步复算（安装相应依赖后，仍不得连接设备）：

```sh
python3 cases/g3-s2-20261207/analysis/cores/scatter.py
python3 cases/g3-s2-20261207/analysis/cores/check_scatter_unicorn.py
python3 cases/g3-s2-20261207/analysis/dsp-followup/startup/check_startup.py
python3 cases/g3-s2-20261207/analysis/dsp-followup/writers/check_writes.py
```

上述脚本可能重写对应 `analysis/` 派生结果；先阅读代码和依赖说明。部分历史Ghidra启动脚本含原工作机路径，仅作方法来源；原始 `.gpr/.rep` 不上传。历史采集器 `repo/OpenDJI/sdr/sparrow2_lk_dump.py` 含ADB/USB/UART操作，**不属于离线复核命令，默认禁止运行**。

`地址`、`local VA`、`load VA`含义以各报告为准：CP/L1C/SCP核内低地址不等于高地址转储窗口。派生数据与Unicorn结果只证明离线变换或受控指令行为，不能标为硬件实测。

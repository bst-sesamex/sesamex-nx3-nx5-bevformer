[English](./README.md) | 简体中文

# BEVFormer

适用平台为 **NX-3000-D008-M** 和 **NX-5000-D016-M**。

BEVFormer 多相机 3D 目标检测（tiny / small / base），在 NPU 上按 backbone、encoder、decoder、head 分段部署。模型由 BSTNNX 8.3.1 为这两个平台编译。本仓库提供编译后的模型包、Python 与 C++ 示例、转换配置和测试报告。

## 概述

- **任务**：多相机 3D 检测
- **论文**：https://arxiv.org/abs/2203.17270
- **上游实现**：[fundamentalvision/BEVFormer](https://github.com/fundamentalvision/BEVFormer)
- **工具链**：BSTNNX 8.3.1 (`8.3.1-de1720ad`)
- **板端运行时**：libbsnnrt 0.13.0
训练代码不包含在本仓库中。

### 部署说明

- 分段：`backbone`（ResNet + FPN，`[1,3,480,800]`）、encoder 各段、6 层 Transformer `decoder` 与检测 `head`。`bevformer_tiny` 在 NX-3000-D008-M 上为 3 段，在 NX-5000-D016-M 上为 5 段。
- 运行时示例在 NPU 上执行各编译段并输出原始张量。相机几何、视角变换（BEV pooling）与 3D 解码属于上游流程的主机侧步骤，不包含在本仓库中。

### 上游预训练权重下载

- 官方预训练权重（`bevformer_tiny_epoch_24.pth`、`bevformer_small_epoch_24.pth`、`bevformer_r101_dcn_24ep.pth`）：https://github.com/fundamentalvision/BEVFormer/releases

## 支持的模型

| 模型 | 任务 | 输入 | 段数 | NX-3000-D008-M (FPS) | NX-5000-D016-M (FPS) |
|-|-|-|-:|-:|-:|
| `bevformer_base` | 多相机 3D 检测 | 1x3x480x800 | 3 | 4.94 ([1](benchmarks/a1000/bevformer_base_backbone-a1000/bev3d.md) + [2](benchmarks/a1000/bevformer_base_decoder-a1000/bev3d.md) + [3](benchmarks/a1000/bevformer_base_head-a1000/bev3d.md)) | 7.19 ([1](benchmarks/c1200/bevformer_base_backbone-c1200/bev3d.md) + [2](benchmarks/c1200/bevformer_base_decoder-c1200/bev3d.md) + [3](benchmarks/c1200/bevformer_base_head-c1200/bev3d.md)) |
| `bevformer_small` | 多相机 3D 检测 | 1x3x480x800 | 3 | 4.98 ([1](benchmarks/a1000/bevformer_small_backbone-a1000/bev3d.md) + [2](benchmarks/a1000/bevformer_small_decoder-a1000/bev3d.md) + [3](benchmarks/a1000/bevformer_small_head-a1000/bev3d.md)) | 7.25 ([1](benchmarks/c1200/bevformer_small_backbone-c1200/bev3d.md) + [2](benchmarks/c1200/bevformer_small_decoder-c1200/bev3d.md) + [3](benchmarks/c1200/bevformer_small_head-c1200/bev3d.md)) |
| `bevformer_tiny` | 多相机 3D 检测 | 1x3x480x800 | 3 / 5（NX-3000-D008-M / NX-5000-D016-M） | 5.39 ([1](benchmarks/a1000/bevformer_tiny_backbone-a1000/bev3d.md) + [2](benchmarks/a1000/bevformer_tiny_decoder-a1000/bev3d.md) + [3](benchmarks/a1000/bevformer_tiny_head-a1000/bev3d.md)) | 6.87 ([1](benchmarks/c1200/bevformer_tiny_backbone-c1200/bev3d.md) + [2](benchmarks/c1200/bevformer_tiny_encoder_preprocess-c1200/bev3d.md) + [3](benchmarks/c1200/bevformer_tiny_encoder_downsample-c1200/bev3d.md) + [4](benchmarks/c1200/bevformer_tiny_decoder-c1200/bev3d.md) + [5](benchmarks/c1200/bevformer_tiny_head-c1200/bev3d.md)) |

基准测试按每包一次计时，仅输出原始张量。图像段按单路输入计时，多路相机重复调用、主机侧几何变换和解码均不计入。

每个模型包使用随机输入，batch 为 1。首次预热后，在板端用单调时钟仅测量 `bsnn_run` 和 `bsnn_wait`，不计输入复制、显式内存同步及 CPU 前后处理。每轮执行 N 次并计算平均时延，取 3 轮平均时延的中位数。折算 FPS 为 1000 除以时延（毫秒）。单包速率采用工具未舍入的时延换算，分段合计采用报告中各段的毫秒值。稳定性测试独立计数。多段模型按每个包独立测得的时延各计一次后求和，未计入段间处理和重复调用。此值不能代表完整任务吞吐量。 [测试方法](./evaluator/README_cn.md)

## 模型包

| 平台 | 模型 | 包目录（按执行顺序） | 大小 | 编译配置 | 测试报告 |
|-|-|-|-:|-|-|
| NX-3000-D008-M | `bevformer_base` | `bevformer_base_backbone-a1000` → `bevformer_base_decoder-a1000` → `bevformer_base_head-a1000` | 64.0 MiB | [1](conversion/configs/a1000/bevformer_base_backbone-a1000/bev3d.yaml) [2](conversion/configs/a1000/bevformer_base_decoder-a1000/bev3d.yaml) [3](conversion/configs/a1000/bevformer_base_head-a1000/bev3d.yaml) | [1](benchmarks/a1000/bevformer_base_backbone-a1000/bev3d.md) [2](benchmarks/a1000/bevformer_base_decoder-a1000/bev3d.md) [3](benchmarks/a1000/bevformer_base_head-a1000/bev3d.md) |
| NX-5000-D016-M | `bevformer_base` | `bevformer_base_backbone-c1200` → `bevformer_base_decoder-c1200` → `bevformer_base_head-c1200` | 62.7 MiB | [1](conversion/configs/c1200/bevformer_base_backbone-c1200/bev3d.yaml) [2](conversion/configs/c1200/bevformer_base_decoder-c1200/bev3d.yaml) [3](conversion/configs/c1200/bevformer_base_head-c1200/bev3d.yaml) | [1](benchmarks/c1200/bevformer_base_backbone-c1200/bev3d.md) [2](benchmarks/c1200/bevformer_base_decoder-c1200/bev3d.md) [3](benchmarks/c1200/bevformer_base_head-c1200/bev3d.md) |
| NX-3000-D008-M | `bevformer_small` | `bevformer_small_backbone-a1000` → `bevformer_small_decoder-a1000` → `bevformer_small_head-a1000` | 61.9 MiB | [1](conversion/configs/a1000/bevformer_small_backbone-a1000/bev3d.yaml) [2](conversion/configs/a1000/bevformer_small_decoder-a1000/bev3d.yaml) [3](conversion/configs/a1000/bevformer_small_head-a1000/bev3d.yaml) | [1](benchmarks/a1000/bevformer_small_backbone-a1000/bev3d.md) [2](benchmarks/a1000/bevformer_small_decoder-a1000/bev3d.md) [3](benchmarks/a1000/bevformer_small_head-a1000/bev3d.md) |
| NX-5000-D016-M | `bevformer_small` | `bevformer_small_backbone-c1200` → `bevformer_small_decoder-c1200` → `bevformer_small_head-c1200` | 60.6 MiB | [1](conversion/configs/c1200/bevformer_small_backbone-c1200/bev3d.yaml) [2](conversion/configs/c1200/bevformer_small_decoder-c1200/bev3d.yaml) [3](conversion/configs/c1200/bevformer_small_head-c1200/bev3d.yaml) | [1](benchmarks/c1200/bevformer_small_backbone-c1200/bev3d.md) [2](benchmarks/c1200/bevformer_small_decoder-c1200/bev3d.md) [3](benchmarks/c1200/bevformer_small_head-c1200/bev3d.md) |
| NX-3000-D008-M | `bevformer_tiny` | `bevformer_tiny_backbone-a1000` → `bevformer_tiny_decoder-a1000` → `bevformer_tiny_head-a1000` | 43.4 MiB | [1](conversion/configs/a1000/bevformer_tiny_backbone-a1000/bev3d.yaml) [2](conversion/configs/a1000/bevformer_tiny_decoder-a1000/bev3d.yaml) [3](conversion/configs/a1000/bevformer_tiny_head-a1000/bev3d.yaml) | [1](benchmarks/a1000/bevformer_tiny_backbone-a1000/bev3d.md) [2](benchmarks/a1000/bevformer_tiny_decoder-a1000/bev3d.md) [3](benchmarks/a1000/bevformer_tiny_head-a1000/bev3d.md) |
| NX-5000-D016-M | `bevformer_tiny` | `bevformer_tiny_backbone-c1200` → `bevformer_tiny_encoder_preprocess-c1200` → `bevformer_tiny_encoder_downsample-c1200` → `bevformer_tiny_decoder-c1200` → `bevformer_tiny_head-c1200` | 49.5 MiB | [1](conversion/configs/c1200/bevformer_tiny_backbone-c1200/bev3d.yaml) [2](conversion/configs/c1200/bevformer_tiny_encoder_preprocess-c1200/bev3d.yaml) [3](conversion/configs/c1200/bevformer_tiny_encoder_downsample-c1200/bev3d.yaml) [4](conversion/configs/c1200/bevformer_tiny_decoder-c1200/bev3d.yaml) [5](conversion/configs/c1200/bevformer_tiny_head-c1200/bev3d.yaml) | [1](benchmarks/c1200/bevformer_tiny_backbone-c1200/bev3d.md) [2](benchmarks/c1200/bevformer_tiny_encoder_preprocess-c1200/bev3d.md) [3](benchmarks/c1200/bevformer_tiny_encoder_downsample-c1200/bev3d.md) [4](benchmarks/c1200/bevformer_tiny_decoder-c1200/bev3d.md) [5](benchmarks/c1200/bevformer_tiny_head-c1200/bev3d.md) |

模型包在本仓库 `model/<芯片>/<包目录>/` 下，克隆后可直接在板端使用。执行 `sh tools/verify.sh --chip <芯片> <模型>` 按 `manifest.yaml` 校验每个文件的 SHA256。

## 目录结构

```text
.
├── README.md / README_cn.md
├── LICENSE                                # MIT 许可
├── manifest.yaml                          # 模型索引与逐文件 SHA256
├── model/<chip>/<package>/                # 编译后的模型包
├── conversion/                            # 导出脚本与编译配置
├── benchmarks/<chip>/<package>/<task>.md  # 逐包测试报告
├── runtime/{common,cpp,python}/           # Python 与 C++ 示例、公共头文件
├── evaluator/                             # 性能与精度评测说明
├── test_data/                             # 示例输入与参考输出
├── tools/                                 # zoo.py、校验 / 运行 / 测速脚本、bsnn_bench
```

## 快速开始

板端需要：libbsnnrt 0.13.0 与 PyBSNN，Python 3 及 numpy、opencv-python、PyYAML，C++ 示例需要 g++ / CMake。

在板端执行 `python3 -c "import pybsnn"` 检查依赖。若未安装，请从目标板系统镜像配套的 SDK 发布包获取匹配 Python ABI 和 libbsnnrt 的 wheel，复制到板端后执行以下命令。仓库不含 wheel。

```bash
read -r -p "PyBSNN wheel path: " PYBSNN_WHEEL
sh tools/install_pybsnn.sh "$PYBSNN_WHEEL"
```

```bash
# 板端，在仓库根目录执行（在 NX-3000-D008-M 平台上使用 --chip a1000）
python3 tools/zoo.py list
sh tools/verify.sh --chip c1200 bevformer_base
sh tools/run.sh bevformer_base --chip c1200
sh tools/benchmark.sh bevformer_base --chip c1200

# Python 示例（PyBSNN）
(cd runtime/python && python3 pybsnn_demo.py)

# C++ 示例（板端原生编译）
sh tools/build.sh
(cd runtime/cpp && bash run_demo.sh)
```

自行转换与编译模型见 [conversion/README_cn.md](./conversion/README_cn.md)。

## 许可

本仓库的代码与文档采用 MIT 许可，见 [LICENSE](./LICENSE)。

模型源自下列第三方项目与数据集，使用、再分发编译后的模型时须同时遵守其许可：

| 组件 | 来源 | 许可 |
|-|-|-|
| 模型代码与权重 | [fundamentalvision/BEVFormer](https://github.com/fundamentalvision/BEVFormer) | Apache-2.0 |
| 训练数据 | [nuScenes (CC BY-NC-SA 4.0)](https://www.nuscenes.org/terms-of-use) | CC BY-NC-SA 4.0 |

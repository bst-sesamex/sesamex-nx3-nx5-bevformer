English | [简体中文](./README_cn.md)

# BEVFormer

Supported platforms: **NX-3000-D008-M** and **NX-5000-D016-M**.

Multi-camera 3D object detection with BEVFormer (tiny, small and base), compiled for the NPU as backbone, encoder, decoder and head parts. The models are compiled with BSTNNX 8.3.1 for both platforms. This repository provides the compiled packages, Python and C++ samples, conversion configs and test reports.

## Overview

- **Task**: Multi-camera 3D detection
- **Paper**: https://arxiv.org/abs/2203.17270
- **Upstream**: [fundamentalvision/BEVFormer](https://github.com/fundamentalvision/BEVFormer)
- **Toolchain**: BSTNNX 8.3.1 (`8.3.1-de1720ad`)
- **Board runtime**: libbsnnrt 0.13.0
Training code is not part of this repository.

### Deployment notes

- Parts: `backbone` (ResNet + FPN, `[1,3,480,800]`), encoder stages, a 6-layer transformer `decoder` and the detection `head`. `bevformer_tiny` uses 3 parts on NX-3000-D008-M and 5 parts on NX-5000-D016-M.
- The runtime samples run every compiled part on the NPU and report the raw output tensors. Camera geometry, view transformation (BEV pooling) and 3D decoding are host-side steps of the upstream pipeline and are not part of this repository.

### Upstream pretrained weights

- Official checkpoints (`bevformer_tiny_epoch_24.pth`, `bevformer_small_epoch_24.pth`, `bevformer_r101_dcn_24ep.pth`): https://github.com/fundamentalvision/BEVFormer/releases

## Supported models

| Model | Task | Input | Parts | NX-3000-D008-M (FPS) | NX-5000-D016-M (FPS) |
|-|-|-|-:|-:|-:|
| `bevformer_base` | Multi-camera 3D detection | 1x3x480x800 | 3 | 4.94 ([1](benchmarks/a1000/bevformer_base_backbone-a1000/bev3d.md) + [2](benchmarks/a1000/bevformer_base_decoder-a1000/bev3d.md) + [3](benchmarks/a1000/bevformer_base_head-a1000/bev3d.md)) | 7.19 ([1](benchmarks/c1200/bevformer_base_backbone-c1200/bev3d.md) + [2](benchmarks/c1200/bevformer_base_decoder-c1200/bev3d.md) + [3](benchmarks/c1200/bevformer_base_head-c1200/bev3d.md)) |
| `bevformer_small` | Multi-camera 3D detection | 1x3x480x800 | 3 | 4.98 ([1](benchmarks/a1000/bevformer_small_backbone-a1000/bev3d.md) + [2](benchmarks/a1000/bevformer_small_decoder-a1000/bev3d.md) + [3](benchmarks/a1000/bevformer_small_head-a1000/bev3d.md)) | 7.25 ([1](benchmarks/c1200/bevformer_small_backbone-c1200/bev3d.md) + [2](benchmarks/c1200/bevformer_small_decoder-c1200/bev3d.md) + [3](benchmarks/c1200/bevformer_small_head-c1200/bev3d.md)) |
| `bevformer_tiny` | Multi-camera 3D detection | 1x3x480x800 | 3 / 5 (NX-3000-D008-M / NX-5000-D016-M) | 5.39 ([1](benchmarks/a1000/bevformer_tiny_backbone-a1000/bev3d.md) + [2](benchmarks/a1000/bevformer_tiny_decoder-a1000/bev3d.md) + [3](benchmarks/a1000/bevformer_tiny_head-a1000/bev3d.md)) | 6.87 ([1](benchmarks/c1200/bevformer_tiny_backbone-c1200/bev3d.md) + [2](benchmarks/c1200/bevformer_tiny_encoder_preprocess-c1200/bev3d.md) + [3](benchmarks/c1200/bevformer_tiny_encoder_downsample-c1200/bev3d.md) + [4](benchmarks/c1200/bevformer_tiny_decoder-c1200/bev3d.md) + [5](benchmarks/c1200/bevformer_tiny_head-c1200/bev3d.md)) |

The benchmark counts each package once and returns raw tensors. The image stage uses one camera input. Repeated calls for other views, host geometry and decoding are excluded.

Each package runs with random inputs and batch size 1. After one warm-up, a monotonic clock on the board measures only `bsnn_run` and `bsnn_wait`. Input copies, explicit memory synchronization and CPU pre- and post-processing are excluded. Each of three rounds averages N calls. The reported latency is the median of the three round means. Equivalent FPS is 1000 divided by latency in milliseconds. Single-package rates use the unrounded latency. Split-model sums use the displayed millisecond values. Stability is measured separately. For split models, each package contributes its independently measured latency once. This sum excludes inter-stage processing and repeated calls. It does not measure full task throughput. [Method](./evaluator/README.md)

## Model packages

| Platform | Model | Package directories (execution order) | Size | Config | Report |
|-|-|-|-:|-|-|
| NX-3000-D008-M | `bevformer_base` | `bevformer_base_backbone-a1000` → `bevformer_base_decoder-a1000` → `bevformer_base_head-a1000` | 64.0 MiB | [1](conversion/configs/a1000/bevformer_base_backbone-a1000/bev3d.yaml) [2](conversion/configs/a1000/bevformer_base_decoder-a1000/bev3d.yaml) [3](conversion/configs/a1000/bevformer_base_head-a1000/bev3d.yaml) | [1](benchmarks/a1000/bevformer_base_backbone-a1000/bev3d.md) [2](benchmarks/a1000/bevformer_base_decoder-a1000/bev3d.md) [3](benchmarks/a1000/bevformer_base_head-a1000/bev3d.md) |
| NX-5000-D016-M | `bevformer_base` | `bevformer_base_backbone-c1200` → `bevformer_base_decoder-c1200` → `bevformer_base_head-c1200` | 62.7 MiB | [1](conversion/configs/c1200/bevformer_base_backbone-c1200/bev3d.yaml) [2](conversion/configs/c1200/bevformer_base_decoder-c1200/bev3d.yaml) [3](conversion/configs/c1200/bevformer_base_head-c1200/bev3d.yaml) | [1](benchmarks/c1200/bevformer_base_backbone-c1200/bev3d.md) [2](benchmarks/c1200/bevformer_base_decoder-c1200/bev3d.md) [3](benchmarks/c1200/bevformer_base_head-c1200/bev3d.md) |
| NX-3000-D008-M | `bevformer_small` | `bevformer_small_backbone-a1000` → `bevformer_small_decoder-a1000` → `bevformer_small_head-a1000` | 61.9 MiB | [1](conversion/configs/a1000/bevformer_small_backbone-a1000/bev3d.yaml) [2](conversion/configs/a1000/bevformer_small_decoder-a1000/bev3d.yaml) [3](conversion/configs/a1000/bevformer_small_head-a1000/bev3d.yaml) | [1](benchmarks/a1000/bevformer_small_backbone-a1000/bev3d.md) [2](benchmarks/a1000/bevformer_small_decoder-a1000/bev3d.md) [3](benchmarks/a1000/bevformer_small_head-a1000/bev3d.md) |
| NX-5000-D016-M | `bevformer_small` | `bevformer_small_backbone-c1200` → `bevformer_small_decoder-c1200` → `bevformer_small_head-c1200` | 60.6 MiB | [1](conversion/configs/c1200/bevformer_small_backbone-c1200/bev3d.yaml) [2](conversion/configs/c1200/bevformer_small_decoder-c1200/bev3d.yaml) [3](conversion/configs/c1200/bevformer_small_head-c1200/bev3d.yaml) | [1](benchmarks/c1200/bevformer_small_backbone-c1200/bev3d.md) [2](benchmarks/c1200/bevformer_small_decoder-c1200/bev3d.md) [3](benchmarks/c1200/bevformer_small_head-c1200/bev3d.md) |
| NX-3000-D008-M | `bevformer_tiny` | `bevformer_tiny_backbone-a1000` → `bevformer_tiny_decoder-a1000` → `bevformer_tiny_head-a1000` | 43.4 MiB | [1](conversion/configs/a1000/bevformer_tiny_backbone-a1000/bev3d.yaml) [2](conversion/configs/a1000/bevformer_tiny_decoder-a1000/bev3d.yaml) [3](conversion/configs/a1000/bevformer_tiny_head-a1000/bev3d.yaml) | [1](benchmarks/a1000/bevformer_tiny_backbone-a1000/bev3d.md) [2](benchmarks/a1000/bevformer_tiny_decoder-a1000/bev3d.md) [3](benchmarks/a1000/bevformer_tiny_head-a1000/bev3d.md) |
| NX-5000-D016-M | `bevformer_tiny` | `bevformer_tiny_backbone-c1200` → `bevformer_tiny_encoder_preprocess-c1200` → `bevformer_tiny_encoder_downsample-c1200` → `bevformer_tiny_decoder-c1200` → `bevformer_tiny_head-c1200` | 49.5 MiB | [1](conversion/configs/c1200/bevformer_tiny_backbone-c1200/bev3d.yaml) [2](conversion/configs/c1200/bevformer_tiny_encoder_preprocess-c1200/bev3d.yaml) [3](conversion/configs/c1200/bevformer_tiny_encoder_downsample-c1200/bev3d.yaml) [4](conversion/configs/c1200/bevformer_tiny_decoder-c1200/bev3d.yaml) [5](conversion/configs/c1200/bevformer_tiny_head-c1200/bev3d.yaml) | [1](benchmarks/c1200/bevformer_tiny_backbone-c1200/bev3d.md) [2](benchmarks/c1200/bevformer_tiny_encoder_preprocess-c1200/bev3d.md) [3](benchmarks/c1200/bevformer_tiny_encoder_downsample-c1200/bev3d.md) [4](benchmarks/c1200/bevformer_tiny_decoder-c1200/bev3d.md) [5](benchmarks/c1200/bevformer_tiny_head-c1200/bev3d.md) |

The model packages are stored in this repository under `model/<chip>/<package>/` and can be used on the board right after cloning. Run `sh tools/verify.sh --chip <chip> <model>` to check every file against the SHA256 in `manifest.yaml`.

## Layout

```text
.
├── README.md / README_cn.md
├── LICENSE                                # MIT
├── manifest.yaml                          # model index and per-file SHA256
├── model/<chip>/<package>/                # compiled model packages
├── conversion/                            # export scripts and compile configs
├── benchmarks/<chip>/<package>/<task>.md  # per-package test report
├── runtime/{common,cpp,python}/           # Python and C++ samples, shared headers
├── evaluator/                             # benchmark and accuracy instructions
├── test_data/                             # sample inputs and reference outputs
├── tools/                                 # zoo.py, verify / run / benchmark scripts, bsnn_bench
```

## Quick start

Requirements on the board: libbsnnrt 0.13.0 with PyBSNN, Python 3 with numpy, opencv-python and PyYAML, and g++ / CMake for the C++ sample.

Check the board installation with `python3 -c "import pybsnn"`. To install PyBSNN, obtain a wheel matching the board image, Python ABI and libbsnnrt from the corresponding SDK release. Copy it to the board. The repository does not include a wheel.

```bash
read -r -p "PyBSNN wheel path: " PYBSNN_WHEEL
sh tools/install_pybsnn.sh "$PYBSNN_WHEEL"
```

```bash
# On the board, from the repository root (use --chip a1000 on NX-3000-D008-M)
python3 tools/zoo.py list
sh tools/verify.sh --chip c1200 bevformer_base
sh tools/run.sh bevformer_base --chip c1200
sh tools/benchmark.sh bevformer_base --chip c1200

# Python sample (PyBSNN)
(cd runtime/python && python3 pybsnn_demo.py)

# C++ sample (native build on the board)
sh tools/build.sh
(cd runtime/cpp && bash run_demo.sh)
```

To compile the models yourself, see [conversion/README.md](./conversion/README.md).

## License

The code and documentation in this repository are licensed under the MIT License, see [LICENSE](./LICENSE).

The models are derived from the third-party projects and datasets below. Use and redistribution of the compiled models must also follow their licenses:

| Component | Source | License |
|-|-|-|
| Model code and weights | [fundamentalvision/BEVFormer](https://github.com/fundamentalvision/BEVFormer) | Apache-2.0 |
| Training data | [nuScenes (CC BY-NC-SA 4.0)](https://www.nuscenes.org/terms-of-use) | CC BY-NC-SA 4.0 |

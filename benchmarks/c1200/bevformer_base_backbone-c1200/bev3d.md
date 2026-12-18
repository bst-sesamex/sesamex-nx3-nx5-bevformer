# BEVFormer · `bevformer_base_backbone-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `bevformer_base` · part 1 of 3 (`backbone`)

Parts in execution order: **`bevformer_base_backbone-c1200`** → [`bevformer_base_decoder-c1200`](../../../benchmarks/c1200/bevformer_base_decoder-c1200/bev3d.md) → [`bevformer_base_head-c1200`](../../../benchmarks/c1200/bevformer_base_head-c1200/bev3d.md)

## Test environment

| Item | Value |
|---|---|
| Board | Aura · NX-5 (C1200) |
| System | BST OS `V2.1.1_20261210-224245_391612`, kernel `6.1.64-rt17` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.2.3`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **27.324 ms** (rounds: 27.324, 27.345, 27.324 ms, 20 inferences per round) |
| Equivalent rate | **36.60 FPS** |
| Probe latency | 27.324 ms |
| NPU memory | 228.3 MiB (weights 44.5 MiB, internal 176.0 MiB, I/O 7.8 MiB) |
| Stability | 178 inferences in 5.03 s, 0 failures |
| `bevformer_base` (each package once) | **139.094 ms / 7.19 FPS** |
| Model UID | `0x66efa2bf` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `image` | 1x3x480x800 | INT8 | DEFAULT | DWH |
| outputs | 4 tensors | | | |

## Package

Directory `model/c1200/bevformer_base_backbone-c1200/`, compiled from [`conversion/configs/c1200/bevformer_base_backbone-c1200/bev3d.yaml`](../../../conversion/configs/c1200/bevformer_base_backbone-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `bevformer_base_backbone.ModelGraph.bin` | 568 | `c5772de084ac35a96583c245b2fc4d986316ff116119f4945e61a425d26d025b` |
| `bevformer_base_backbone.ModelGraph.bin.txt` | 9,883 | `bd3c667d285cf6f0d487849261e8a73ca6cce72c8e12ac01073cb23a81b091e3` |
| `bevformer_base_backbone.meta` | 14,767 | `c4f00e60159803bcb24a8a25b73b8bfe80ad1f6bb58d057a89c4061da045a3c8` |
| `bevformer_base_backbone.sdag.bin` | 54,784 | `9b16b042d53925eca09ec7d39b340d189a264dc6e0d311898a0dad0bdf9c83de` |
| `weights.bin` | 46,618,624 | `e0dd7bb7e1458c4cece26794b5a3ba053cff9ef535334f5e8f5d7ba595a799eb` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 bevformer_base
sh tools/benchmark.sh bevformer_base --chip c1200
```

# BEVFormer · `bevformer_base_backbone-a1000`

Multi-camera 3D detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `bevformer_base` · part 1 of 3 (`backbone`)

Parts in execution order: **`bevformer_base_backbone-a1000`** → [`bevformer_base_decoder-a1000`](../../../benchmarks/a1000/bevformer_base_decoder-a1000/bev3d.md) → [`bevformer_base_head-a1000`](../../../benchmarks/a1000/bevformer_base_head-a1000/bev3d.md)

## Test environment

| Item | Value |
|---|---|
| Board | Kalos · NX-3 (A1000) |
| System | BST OS `2.1.0_20261117-001338_371859`, kernel `5.10.59+2.0.0-rt52` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.1.5`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **44.869 ms** (rounds: 44.867, 44.869, 44.872 ms, 20 inferences per round) |
| Equivalent rate | **22.29 FPS** |
| Probe latency | 44.812 ms |
| NPU memory | 228.3 MiB (weights 44.5 MiB, internal 176.0 MiB, I/O 7.8 MiB) |
| Stability | 107 inferences in 5.01 s, 0 failures |
| `bevformer_base` (each package once) | **202.551 ms / 4.94 FPS** |
| Model UID | `0x8e1f6d12` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `image` | 1x3x480x800 | INT8 | DEFAULT | DWH |
| outputs | 4 tensors | | | |

## Package

Directory `model/a1000/bevformer_base_backbone-a1000/`, compiled from [`conversion/configs/a1000/bevformer_base_backbone-a1000/bev3d.yaml`](../../../conversion/configs/a1000/bevformer_base_backbone-a1000/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `bevformer_base_backbone.ModelGraph.bin` | 568 | `c5772de084ac35a96583c245b2fc4d986316ff116119f4945e61a425d26d025b` |
| `bevformer_base_backbone.ModelGraph.bin.txt` | 9,883 | `bd3c667d285cf6f0d487849261e8a73ca6cce72c8e12ac01073cb23a81b091e3` |
| `bevformer_base_backbone.meta` | 14,769 | `0d563ab56da9b4d432f203c2e4d029431569dd11007ebee0420979d52f78cea5` |
| `bevformer_base_backbone.sdag.bin` | 54,784 | `eb0dd8ea4f51bb0ef7e9f233feb13b32295715d3960969a3708fa11c11f97daa` |
| `weights.bin` | 46,618,624 | `4f15da537acec50d7e77598d3f05833a026c7e18f4f31b6bae0daee1dadc5e9c` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 bevformer_base
sh tools/benchmark.sh bevformer_base --chip a1000
```

# BEVFormer · `bevformer_small_backbone-a1000`

Multi-camera 3D detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `bevformer_small` · part 1 of 3 (`backbone`)

Parts in execution order: **`bevformer_small_backbone-a1000`** → [`bevformer_small_decoder-a1000`](../../../benchmarks/a1000/bevformer_small_decoder-a1000/bev3d.md) → [`bevformer_small_head-a1000`](../../../benchmarks/a1000/bevformer_small_head-a1000/bev3d.md)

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
| Latency (median) | **42.858 ms** (rounds: 42.852, 42.860, 42.858 ms, 20 inferences per round) |
| Equivalent rate | **23.33 FPS** |
| Probe latency | 42.782 ms |
| NPU memory | 217.9 MiB (weights 42.4 MiB, internal 169.6 MiB, I/O 6.0 MiB) |
| Stability | 112 inferences in 5.01 s, 0 failures |
| `bevformer_small` (each package once) | **200.665 ms / 4.98 FPS** |
| Model UID | `0x9052eb70` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `image` | 1x3x480x800 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/bevformer_small_backbone-a1000/`, compiled from [`conversion/configs/a1000/bevformer_small_backbone-a1000/bev3d.yaml`](../../../conversion/configs/a1000/bevformer_small_backbone-a1000/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `bevformer_small_backbone.ModelGraph.bin` | 560 | `855d04e8c0328fcdda016d9786e03b70a7e6366cb874c333e7343b69548533ed` |
| `bevformer_small_backbone.ModelGraph.bin.txt` | 9,715 | `e3467192bf120e8cbe0cb0b748d2a07b2ea897348da6755f71464cf61a26f221` |
| `bevformer_small_backbone.meta` | 5,931 | `6c617422ebef372e5ff917f6e9fad05e57c2e76c513b89dfeed6d1f94d73e9ea` |
| `bevformer_small_backbone.sdag.bin` | 53,760 | `0fdc8a6120e00558ee32c6eb1806a7a0ca33f5a898c4ca4ded823fb16bf6b33e` |
| `weights.bin` | 44,441,600 | `2458aee3b352745463c73c0c3b139edd6aeb59fc1ea8e114cc92b0f1cdf61a62` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 bevformer_small
sh tools/benchmark.sh bevformer_small --chip a1000
```

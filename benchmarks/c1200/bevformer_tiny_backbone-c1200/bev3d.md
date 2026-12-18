# BEVFormer · `bevformer_tiny_backbone-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `bevformer_tiny` · part 1 of 5 (`backbone`)

Parts in execution order: **`bevformer_tiny_backbone-c1200`** → [`bevformer_tiny_encoder_preprocess-c1200`](../../../benchmarks/c1200/bevformer_tiny_encoder_preprocess-c1200/bev3d.md) → [`bevformer_tiny_encoder_downsample-c1200`](../../../benchmarks/c1200/bevformer_tiny_encoder_downsample-c1200/bev3d.md) → [`bevformer_tiny_decoder-c1200`](../../../benchmarks/c1200/bevformer_tiny_decoder-c1200/bev3d.md) → [`bevformer_tiny_head-c1200`](../../../benchmarks/c1200/bevformer_tiny_head-c1200/bev3d.md)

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
| Latency (median) | **16.104 ms** (rounds: 16.101, 16.125, 16.104 ms, 20 inferences per round) |
| Equivalent rate | **62.10 FPS** |
| Probe latency | 16.111 ms |
| NPU memory | 137.5 MiB (weights 23.9 MiB, internal 107.7 MiB, I/O 6.0 MiB) |
| Stability | 295 inferences in 5.00 s, 0 failures |
| `bevformer_tiny` (each package once) | **145.573 ms / 6.87 FPS** |
| Model UID | `0x46353b4d` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x3x480x800 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/bevformer_tiny_backbone-c1200/`, compiled from [`conversion/configs/c1200/bevformer_tiny_backbone-c1200/bev3d.yaml`](../../../conversion/configs/c1200/bevformer_tiny_backbone-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `bevformer_tiny_backbone.ModelGraph.bin` | 264 | `fc6db040420c97edf4224d02145436f32dea62a52821a9772329d6d52f37d30e` |
| `bevformer_tiny_backbone.ModelGraph.bin.txt` | 4,453 | `f4f8fd5123dba0ea8f40045b0c06c33f777b0280eefe577e7da8e8136750ccf4` |
| `bevformer_tiny_backbone.meta` | 6,057 | `3af19f19b58c3f798d0c4c73736c8a474e959ba21eee998fc209eb1027aae74b` |
| `bevformer_tiny_backbone.sdag.bin` | 26,880 | `911b44982eb185643185d6d357ac6b483a9a08da3a5abda0f24b017b7a4d1493` |
| `weights.bin` | 25,014,272 | `05a000bda91dd4f55bc55dad177ec6bb1d2eb7ced1f75408450f1bf6683f36c8` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 bevformer_tiny
sh tools/benchmark.sh bevformer_tiny --chip c1200
```

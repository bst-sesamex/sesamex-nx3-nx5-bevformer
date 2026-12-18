# BEVFormer · `bevformer_small_decoder-a1000`

Multi-camera 3D detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `bevformer_small` · part 2 of 3 (`decoder`)

Parts in execution order: [`bevformer_small_backbone-a1000`](../../../benchmarks/a1000/bevformer_small_backbone-a1000/bev3d.md) → **`bevformer_small_decoder-a1000`** → [`bevformer_small_head-a1000`](../../../benchmarks/a1000/bevformer_small_head-a1000/bev3d.md)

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
| Latency (median) | **146.890 ms** (rounds: 146.918, 146.888, 146.890 ms, 8 inferences per round) |
| Equivalent rate | **6.81 FPS** |
| Probe latency | 146.859 ms |
| NPU memory | 303.9 MiB (weights 17.4 MiB, internal 280.4 MiB, I/O 6.2 MiB) |
| Stability | 34 inferences in 5.04 s, 0 failures |
| `bevformer_small` (each package once) | **200.665 ms / 4.98 FPS** |
| Model UID | `0xe2919ccc` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `bev_embed_after_downsample` | 1x256x128x128 | INT8 | DEFAULT | DWH |
| outputs | 18 tensors | | | |

## Package

Directory `model/a1000/bevformer_small_decoder-a1000/`, compiled from [`conversion/configs/a1000/bevformer_small_decoder-a1000/bev3d.yaml`](../../../conversion/configs/a1000/bevformer_small_decoder-a1000/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `bevformer_small_decoder.ModelGraph.bin` | 1,268 | `b5546aec4a4a058de5e5336027d098b32d59cf77b1dd992910ed3b72599588b2` |
| `bevformer_small_decoder.ModelGraph.bin.txt` | 22,333 | `cdfc39f2337f613de7777c2c4167790ee3054197e4303a66b72e06775d40c7a2` |
| `bevformer_small_decoder.meta` | 11,442 | `d17fdf380f210462d584ec21de09a6736b0c8c1c9f29bdbd91d4f17fb842968b` |
| `bevformer_small_decoder.sdag.bin` | 279,552 | `efe8b03d42098415ca8048be5afcf1b1a216ac4e0b066fcecaece0373c63b906` |
| `weights.bin` | 18,237,120 | `4a325ba95be73da210c7763f3f932052fb687ea9d7ccb535f8eceabae2d84d44` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 bevformer_small
sh tools/benchmark.sh bevformer_small --chip a1000
```

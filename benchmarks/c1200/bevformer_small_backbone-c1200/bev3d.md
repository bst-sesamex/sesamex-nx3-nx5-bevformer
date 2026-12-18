# BEVFormer · `bevformer_small_backbone-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `bevformer_small` · part 1 of 3 (`backbone`)

Parts in execution order: **`bevformer_small_backbone-c1200`** → [`bevformer_small_decoder-c1200`](../../../benchmarks/c1200/bevformer_small_decoder-c1200/bev3d.md) → [`bevformer_small_head-c1200`](../../../benchmarks/c1200/bevformer_small_head-c1200/bev3d.md)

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
| Latency (median) | **26.096 ms** (rounds: 26.097, 26.079, 26.096 ms, 20 inferences per round) |
| Equivalent rate | **38.32 FPS** |
| Probe latency | 26.066 ms |
| NPU memory | 217.9 MiB (weights 42.4 MiB, internal 169.6 MiB, I/O 6.0 MiB) |
| Stability | 186 inferences in 5.02 s, 0 failures |
| `bevformer_small` (each package once) | **138.000 ms / 7.25 FPS** |
| Model UID | `0x61f9dab9` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `image` | 1x3x480x800 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/bevformer_small_backbone-c1200/`, compiled from [`conversion/configs/c1200/bevformer_small_backbone-c1200/bev3d.yaml`](../../../conversion/configs/c1200/bevformer_small_backbone-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `bevformer_small_backbone.ModelGraph.bin` | 560 | `855d04e8c0328fcdda016d9786e03b70a7e6366cb874c333e7343b69548533ed` |
| `bevformer_small_backbone.ModelGraph.bin.txt` | 9,715 | `e3467192bf120e8cbe0cb0b748d2a07b2ea897348da6755f71464cf61a26f221` |
| `bevformer_small_backbone.meta` | 5,929 | `8587be087736dc0fc3ea35012d887df2a34452edeacf7e2d14ddd4b5e84fb756` |
| `bevformer_small_backbone.sdag.bin` | 53,760 | `aa8c26ecf5d3865505f330cb3df445536c92877a4893ba72ee53b09e7dce75d9` |
| `weights.bin` | 44,441,600 | `097137b1018d7f3a045aeafeedbcc5b1f70bcb659ecd658f53197c36601d7356` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 bevformer_small
sh tools/benchmark.sh bevformer_small --chip c1200
```

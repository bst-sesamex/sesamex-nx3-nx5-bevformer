# BEVFormer · `bevformer_small_decoder-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `bevformer_small` · part 2 of 3 (`decoder`)

Parts in execution order: [`bevformer_small_backbone-c1200`](../../../benchmarks/c1200/bevformer_small_backbone-c1200/bev3d.md) → **`bevformer_small_decoder-c1200`** → [`bevformer_small_head-c1200`](../../../benchmarks/c1200/bevformer_small_head-c1200/bev3d.md)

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
| Latency (median) | **104.148 ms** (rounds: 104.186, 104.148, 104.070 ms, 8 inferences per round) |
| Equivalent rate | **9.60 FPS** |
| Probe latency | 104.133 ms |
| NPU memory | 299.1 MiB (weights 16.2 MiB, internal 276.7 MiB, I/O 6.2 MiB) |
| Stability | 48 inferences in 5.03 s, 0 failures |
| `bevformer_small` (each package once) | **138.000 ms / 7.25 FPS** |
| Model UID | `0x61a6fb51` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `bev_embed_after_downsample` | 1x256x128x128 | INT8 | DEFAULT | DWH |
| outputs | 18 tensors | | | |

## Package

Directory `model/c1200/bevformer_small_decoder-c1200/`, compiled from [`conversion/configs/c1200/bevformer_small_decoder-c1200/bev3d.yaml`](../../../conversion/configs/c1200/bevformer_small_decoder-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `bevformer_small_decoder.ModelGraph.bin` | 1,188 | `9101c7d19aa6e1bc7bbecf1d066e93d1b34ee226f5d7e2a1029df661e850065c` |
| `bevformer_small_decoder.ModelGraph.bin.txt` | 20,879 | `9ba90012a1b8594f86880b008c4dacb66897fc48c03ae7c259f7bd9e217d336b` |
| `bevformer_small_decoder.meta` | 11,439 | `b9151bf998ed48e874f93a9d109ae2299b04a8001f4e2e02599374c11593ed5d` |
| `bevformer_small_decoder.sdag.bin` | 161,792 | `ae44c25f385eddc4748639563a742f33eee4ff47006a2bdcb28738035935db88` |
| `weights.bin` | 17,012,928 | `ac4e30f154f7507f28b7c1bb19a2e44b9ae1f06277da0ae8817e0f6743753aac` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 bevformer_small
sh tools/benchmark.sh bevformer_small --chip c1200
```

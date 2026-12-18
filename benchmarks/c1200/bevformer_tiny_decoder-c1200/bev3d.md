# BEVFormer · `bevformer_tiny_decoder-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `bevformer_tiny` · part 4 of 5 (`decoder`)

Parts in execution order: [`bevformer_tiny_backbone-c1200`](../../../benchmarks/c1200/bevformer_tiny_backbone-c1200/bev3d.md) → [`bevformer_tiny_encoder_preprocess-c1200`](../../../benchmarks/c1200/bevformer_tiny_encoder_preprocess-c1200/bev3d.md) → [`bevformer_tiny_encoder_downsample-c1200`](../../../benchmarks/c1200/bevformer_tiny_encoder_downsample-c1200/bev3d.md) → **`bevformer_tiny_decoder-c1200`** → [`bevformer_tiny_head-c1200`](../../../benchmarks/c1200/bevformer_tiny_head-c1200/bev3d.md)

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
| Latency (median) | **104.016 ms** (rounds: 104.073, 103.963, 104.016 ms, 8 inferences per round) |
| Equivalent rate | **9.61 FPS** |
| Probe latency | 104.008 ms |
| NPU memory | 299.1 MiB (weights 16.2 MiB, internal 276.7 MiB, I/O 6.2 MiB) |
| Stability | 48 inferences in 5.03 s, 0 failures |
| `bevformer_tiny` (each package once) | **145.573 ms / 6.87 FPS** |
| Model UID | `0xabd1ada6` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `bev_embed_after_downsample` | 1x256x128x128 | INT8 | DEFAULT | DWH |
| outputs | 18 tensors | | | |

## Package

Directory `model/c1200/bevformer_tiny_decoder-c1200/`, compiled from [`conversion/configs/c1200/bevformer_tiny_decoder-c1200/bev3d.yaml`](../../../conversion/configs/c1200/bevformer_tiny_decoder-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `bevformer_tiny_decoder.ModelGraph.bin` | 1,188 | `9101c7d19aa6e1bc7bbecf1d066e93d1b34ee226f5d7e2a1029df661e850065c` |
| `bevformer_tiny_decoder.ModelGraph.bin.txt` | 20,879 | `9ba90012a1b8594f86880b008c4dacb66897fc48c03ae7c259f7bd9e217d336b` |
| `bevformer_tiny_decoder.meta` | 11,441 | `c250762d8ac4cb5c6220f1b00d9cb4dac0c99865b1cc56851e313a5ee14e6ff3` |
| `bevformer_tiny_decoder.sdag.bin` | 161,792 | `c9371a3048e011dc0ec1413e538a6fa80125c868e497d61827c4283dcbbe8e54` |
| `weights.bin` | 17,012,928 | `27422916b2e41489051763e716b49eb63998304486bd0a1e78d1501ac6fe07ef` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 bevformer_tiny
sh tools/benchmark.sh bevformer_tiny --chip c1200
```

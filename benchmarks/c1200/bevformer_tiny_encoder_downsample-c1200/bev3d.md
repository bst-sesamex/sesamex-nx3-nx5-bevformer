# BEVFormer · `bevformer_tiny_encoder_downsample-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `bevformer_tiny` · part 3 of 5 (`encoder_downsample`)

Parts in execution order: [`bevformer_tiny_backbone-c1200`](../../../benchmarks/c1200/bevformer_tiny_backbone-c1200/bev3d.md) → [`bevformer_tiny_encoder_preprocess-c1200`](../../../benchmarks/c1200/bevformer_tiny_encoder_preprocess-c1200/bev3d.md) → **`bevformer_tiny_encoder_downsample-c1200`** → [`bevformer_tiny_decoder-c1200`](../../../benchmarks/c1200/bevformer_tiny_decoder-c1200/bev3d.md) → [`bevformer_tiny_head-c1200`](../../../benchmarks/c1200/bevformer_tiny_head-c1200/bev3d.md)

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
| Latency (median) | **16.646 ms** (rounds: 16.652, 16.646, 16.645 ms, 20 inferences per round) |
| Equivalent rate | **60.07 FPS** |
| Probe latency | 16.672 ms |
| NPU memory | 74.3 MiB (weights 2.3 MiB, internal 4.0 MiB, I/O 68.0 MiB) |
| Stability | 199 inferences in 5.02 s, 0 failures |
| `bevformer_tiny` (each package once) | **145.573 ms / 6.87 FPS** |
| Model UID | `0xfdf88299` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `bev_embed_before_downsample` | 1x256x512x512 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/bevformer_tiny_encoder_downsample-c1200/`, compiled from [`conversion/configs/c1200/bevformer_tiny_encoder_downsample-c1200/bev3d.yaml`](../../../conversion/configs/c1200/bevformer_tiny_encoder_downsample-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `bevformer_tiny_encoder_downsample.ModelGraph.bin` | 40 | `ecf7a9d46ae202a3c0bf9348d6d9ff06ff2a4f7f856bcb307cdc8760ad85ef0d` |
| `bevformer_tiny_encoder_downsample.ModelGraph.bin.txt` | 492 | `abcee167302ef10b552c2a6acd4b7eeba333941cdafae7c505a61c614d972545` |
| `bevformer_tiny_encoder_downsample.meta` | 7,264 | `8e37a45d78b16a6efdb4f4a9b86a290472cce7f8e12a2af011e3c070c138fcb5` |
| `bevformer_tiny_encoder_downsample.sdag.bin` | 2,048 | `ac56d670b1216668a19de3f8043e1eb098d1d440fbfcb9dcd911e5e21fc1ff89` |
| `weights.bin` | 2,363,392 | `f177f2ad1271bf890cbb59b2250d56307cbec50a00742e78858261339f02195b` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 bevformer_tiny
sh tools/benchmark.sh bevformer_tiny --chip c1200
```

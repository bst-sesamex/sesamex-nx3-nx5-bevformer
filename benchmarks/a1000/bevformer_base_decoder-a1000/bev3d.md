# BEVFormer · `bevformer_base_decoder-a1000`

Multi-camera 3D detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `bevformer_base` · part 2 of 3 (`decoder`)

Parts in execution order: [`bevformer_base_backbone-a1000`](../../../benchmarks/a1000/bevformer_base_backbone-a1000/bev3d.md) → **`bevformer_base_decoder-a1000`** → [`bevformer_base_head-a1000`](../../../benchmarks/a1000/bevformer_base_head-a1000/bev3d.md)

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
| Latency (median) | **146.779 ms** (rounds: 146.751, 146.779, 146.817 ms, 8 inferences per round) |
| Equivalent rate | **6.81 FPS** |
| Probe latency | 146.696 ms |
| NPU memory | 303.9 MiB (weights 17.4 MiB, internal 280.4 MiB, I/O 6.2 MiB) |
| Stability | 34 inferences in 5.05 s, 0 failures |
| `bevformer_base` (each package once) | **202.551 ms / 4.94 FPS** |
| Model UID | `0x60dec2be` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `bev_embed_after_downsample` | 1x256x128x128 | INT8 | DEFAULT | DWH |
| outputs | 18 tensors | | | |

## Package

Directory `model/a1000/bevformer_base_decoder-a1000/`, compiled from [`conversion/configs/a1000/bevformer_base_decoder-a1000/bev3d.yaml`](../../../conversion/configs/a1000/bevformer_base_decoder-a1000/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `bevformer_base_decoder.ModelGraph.bin` | 1,268 | `b5546aec4a4a058de5e5336027d098b32d59cf77b1dd992910ed3b72599588b2` |
| `bevformer_base_decoder.ModelGraph.bin.txt` | 22,333 | `cdfc39f2337f613de7777c2c4167790ee3054197e4303a66b72e06775d40c7a2` |
| `bevformer_base_decoder.meta` | 11,444 | `d2cce2595a4cf86c38f090007f45335dc77b549356750afb9ea81fb0e2514b20` |
| `bevformer_base_decoder.sdag.bin` | 279,552 | `5cfb91a0a1253fe4106c1a52511b0b2c43b966324cb50a5b69be69ff84985b47` |
| `weights.bin` | 18,237,120 | `4afaff3d62b19a381bcbcb98a7cd6531f535a603656c41963210c651be4f0a9a` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 bevformer_base
sh tools/benchmark.sh bevformer_base --chip a1000
```

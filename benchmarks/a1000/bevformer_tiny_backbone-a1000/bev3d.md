# BEVFormer · `bevformer_tiny_backbone-a1000`

Multi-camera 3D detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `bevformer_tiny` · part 1 of 3 (`backbone`)

Parts in execution order: **`bevformer_tiny_backbone-a1000`** → [`bevformer_tiny_decoder-a1000`](../../../benchmarks/a1000/bevformer_tiny_decoder-a1000/bev3d.md) → [`bevformer_tiny_head-a1000`](../../../benchmarks/a1000/bevformer_tiny_head-a1000/bev3d.md)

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
| Latency (median) | **27.508 ms** (rounds: 27.508, 27.513, 27.506 ms, 20 inferences per round) |
| Equivalent rate | **36.35 FPS** |
| Probe latency | 27.468 ms |
| NPU memory | 137.5 MiB (weights 23.9 MiB, internal 107.7 MiB, I/O 6.0 MiB) |
| Stability | 171 inferences in 5.03 s, 0 failures |
| `bevformer_tiny` (each package once) | **185.396 ms / 5.39 FPS** |
| Model UID | `0x140aa113` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x3x480x800 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/bevformer_tiny_backbone-a1000/`, compiled from [`conversion/configs/a1000/bevformer_tiny_backbone-a1000/bev3d.yaml`](../../../conversion/configs/a1000/bevformer_tiny_backbone-a1000/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `bevformer_tiny_backbone.ModelGraph.bin` | 264 | `fc6db040420c97edf4224d02145436f32dea62a52821a9772329d6d52f37d30e` |
| `bevformer_tiny_backbone.ModelGraph.bin.txt` | 4,453 | `f4f8fd5123dba0ea8f40045b0c06c33f777b0280eefe577e7da8e8136750ccf4` |
| `bevformer_tiny_backbone.meta` | 6,058 | `4f3478458647797f0407ca38facb2c71cb40c7ae3585235a3b7d6075559a52d9` |
| `bevformer_tiny_backbone.sdag.bin` | 26,880 | `1c01d1e84359c8183b2773c06197ec16b5dc27cedca7ac14d4c89a03506861f3` |
| `weights.bin` | 25,014,272 | `fa47f22ab9ba4c0b0e4b074c6ff59c0bdc57ce37f84b45bcc0f064a470cbbbc4` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 bevformer_tiny
sh tools/benchmark.sh bevformer_tiny --chip a1000
```

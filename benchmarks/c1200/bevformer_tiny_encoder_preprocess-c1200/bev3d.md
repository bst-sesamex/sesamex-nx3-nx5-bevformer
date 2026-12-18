# BEVFormer · `bevformer_tiny_encoder_preprocess-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `bevformer_tiny` · part 2 of 5 (`encoder_preprocess`)

Parts in execution order: [`bevformer_tiny_backbone-c1200`](../../../benchmarks/c1200/bevformer_tiny_backbone-c1200/bev3d.md) → **`bevformer_tiny_encoder_preprocess-c1200`** → [`bevformer_tiny_encoder_downsample-c1200`](../../../benchmarks/c1200/bevformer_tiny_encoder_downsample-c1200/bev3d.md) → [`bevformer_tiny_decoder-c1200`](../../../benchmarks/c1200/bevformer_tiny_decoder-c1200/bev3d.md) → [`bevformer_tiny_head-c1200`](../../../benchmarks/c1200/bevformer_tiny_head-c1200/bev3d.md)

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
| Latency (median) | **1.059 ms** (rounds: 1.061, 1.059, 1.059 ms, 50 inferences per round) |
| Equivalent rate | **944.11 FPS** |
| Probe latency | 1.056 ms |
| NPU memory | 6.7 MiB (weights 5.1 MiB, internal 1.3 MiB, I/O 0.3 MiB) |
| Stability | 4645 inferences in 5.00 s, 0 failures |
| `bevformer_tiny` (each package once) | **145.573 ms / 6.87 FPS** |
| Model UID | `0x9e03d9c9` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `img_feats` | 1x256x15x25 | INT8 | DEFAULT | DWH |
| input `/depth_net/context_se/gate/Sigmoid_output_0` | 1x256x1x1 | INT8 | DEFAULT | DWH |
| input `/depth_net/depth_se/gate/Sigmoid_output_0` | 1x256x1x1 | INT8 | DEFAULT | DWH |
| outputs | 2 tensors | | | |

## Package

Directory `model/c1200/bevformer_tiny_encoder_preprocess-c1200/`, compiled from [`conversion/configs/c1200/bevformer_tiny_encoder_preprocess-c1200/bev3d.yaml`](../../../conversion/configs/c1200/bevformer_tiny_encoder_preprocess-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `bevformer_tiny_encoder_preprocess.ModelGraph.bin` | 128 | `c520c5128dbaf10d64433d0398ef4b095a54728f11391211a031f89394fe5101` |
| `bevformer_tiny_encoder_preprocess.ModelGraph.bin.txt` | 2,039 | `1fa10741211900eafb523d3fef30140604c8ad52e4fd1c0a8099ed183da511a2` |
| `bevformer_tiny_encoder_preprocess.meta` | 8,172 | `45667c0f74d42726251f74194becfce36b50438df3d9ebdb5bf3806bec977d57` |
| `bevformer_tiny_encoder_preprocess.sdag.bin` | 9,984 | `9d677dd60c5664209e2c4799dfae1e7b3f3178e70308c53067c3098b8deac760` |
| `weights.bin` | 5,347,584 | `cd0fefcc5034ab75624073b75a31e83809852d2c6bd5f9707c11f9c8d6bb3f93` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 bevformer_tiny
sh tools/benchmark.sh bevformer_tiny --chip c1200
```

# BEVFormer · `bevformer_tiny_head-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `bevformer_tiny` · part 5 of 5 (`head`)

Parts in execution order: [`bevformer_tiny_backbone-c1200`](../../../benchmarks/c1200/bevformer_tiny_backbone-c1200/bev3d.md) → [`bevformer_tiny_encoder_preprocess-c1200`](../../../benchmarks/c1200/bevformer_tiny_encoder_preprocess-c1200/bev3d.md) → [`bevformer_tiny_encoder_downsample-c1200`](../../../benchmarks/c1200/bevformer_tiny_encoder_downsample-c1200/bev3d.md) → [`bevformer_tiny_decoder-c1200`](../../../benchmarks/c1200/bevformer_tiny_decoder-c1200/bev3d.md) → **`bevformer_tiny_head-c1200`**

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
| Latency (median) | **7.748 ms** (rounds: 7.748, 7.745, 7.755 ms, 50 inferences per round) |
| Equivalent rate | **129.07 FPS** |
| Probe latency | 7.743 ms |
| NPU memory | 13.3 MiB (weights 1.7 MiB, internal 9.7 MiB, I/O 1.9 MiB) |
| Stability | 617 inferences in 5.00 s, 0 failures |
| `bevformer_tiny` (each package once) | **145.573 ms / 6.87 FPS** |
| Model UID | `0xbbc7beaf` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `inter_states_0` | 1x256x1x900 | INT8 | DEFAULT | DWH |
| input `inter_states_1` | 1x256x1x900 | INT8 | DEFAULT | DWH |
| input `inter_states_2` | 1x256x1x900 | INT8 | DEFAULT | DWH |
| input `inter_states_3` | 1x256x1x900 | INT8 | DEFAULT | DWH |
| input `inter_states_4` | 1x256x1x900 | INT8 | DEFAULT | DWH |
| input `inter_states_5` | 1x256x1x900 | INT8 | DEFAULT | DWH |
| input `inter_references_xy_0` | 1x64x1x900 | INT8 | DEFAULT | DWH |
| input `inter_references_xy_1` | 1x64x1x900 | INT8 | DEFAULT | DWH |
| input `inter_references_xy_2` | 1x64x1x900 | INT8 | DEFAULT | DWH |
| input `inter_references_xy_3` | 1x64x1x900 | INT8 | DEFAULT | DWH |
| input `inter_references_xy_4` | 1x64x1x900 | INT8 | DEFAULT | DWH |
| input `inter_references_z_0` | 1x1x1x900 | INT8 | DEFAULT | DWH |
| input `inter_references_z_1` | 1x1x1x900 | INT8 | DEFAULT | DWH |
| input `inter_references_z_2` | 1x1x1x900 | INT8 | DEFAULT | DWH |
| input `inter_references_z_3` | 1x1x1x900 | INT8 | DEFAULT | DWH |
| input `inter_references_z_4` | 1x1x1x900 | INT8 | DEFAULT | DWH |
| outputs | 12 tensors | | | |

## Package

Directory `model/c1200/bevformer_tiny_head-c1200/`, compiled from [`conversion/configs/c1200/bevformer_tiny_head-c1200/bev3d.yaml`](../../../conversion/configs/c1200/bevformer_tiny_head-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `bevformer_tiny_head.ModelGraph.bin` | 764 | `0c17e0b61f391b686349ae730c53a07c82f13d0a8f8cc0ca2e856eb30420b53d` |
| `bevformer_tiny_head.ModelGraph.bin.txt` | 12,418 | `a504cdc9569dfba1fa195c7456969066bd74fd992cad77815121620756cb5117` |
| `bevformer_tiny_head.meta` | 17,331 | `33d305a906818877478b8eb78b9b0611096b1209153973adb682f515c7d148f5` |
| `bevformer_tiny_head.sdag.bin` | 61,696 | `6d67abd66957baac90ca406feb55b046c920fd4380e62097a6113e6cad9e4eb1` |
| `weights.bin` | 1,771,392 | `eabd8116b5d5a48254f0b1c1928bd1fbd6d2d477f2e6e87ccdc2c6f718ef2e28` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 bevformer_tiny
sh tools/benchmark.sh bevformer_tiny --chip c1200
```

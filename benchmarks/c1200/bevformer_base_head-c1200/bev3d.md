# BEVFormer · `bevformer_base_head-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `bevformer_base` · part 3 of 3 (`head`)

Parts in execution order: [`bevformer_base_backbone-c1200`](../../../benchmarks/c1200/bevformer_base_backbone-c1200/bev3d.md) → [`bevformer_base_decoder-c1200`](../../../benchmarks/c1200/bevformer_base_decoder-c1200/bev3d.md) → **`bevformer_base_head-c1200`**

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
| Latency (median) | **7.772 ms** (rounds: 7.782, 7.772, 7.755 ms, 50 inferences per round) |
| Equivalent rate | **128.67 FPS** |
| Probe latency | 7.752 ms |
| NPU memory | 13.3 MiB (weights 1.7 MiB, internal 9.7 MiB, I/O 1.9 MiB) |
| Stability | 617 inferences in 5.00 s, 0 failures |
| `bevformer_base` (each package once) | **139.094 ms / 7.19 FPS** |
| Model UID | `0x48a92e95` |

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

Directory `model/c1200/bevformer_base_head-c1200/`, compiled from [`conversion/configs/c1200/bevformer_base_head-c1200/bev3d.yaml`](../../../conversion/configs/c1200/bevformer_base_head-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `bevformer_base_head.ModelGraph.bin` | 764 | `0c17e0b61f391b686349ae730c53a07c82f13d0a8f8cc0ca2e856eb30420b53d` |
| `bevformer_base_head.ModelGraph.bin.txt` | 12,418 | `a504cdc9569dfba1fa195c7456969066bd74fd992cad77815121620756cb5117` |
| `bevformer_base_head.meta` | 17,328 | `1bebaee9dff69cf6f3f623d19c1db7a7a7b07cfe835613cc0dd0a9218ed8bd77` |
| `bevformer_base_head.sdag.bin` | 61,696 | `f984b6a96d084c4b4346a4c732aab5d082f9b3c56770b3d5ac39b7649f2c317c` |
| `weights.bin` | 1,771,392 | `f8654cc3d499e4350095de91e2700e6b95e48192039c7b6b83464a105cff74b9` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 bevformer_base
sh tools/benchmark.sh bevformer_base --chip c1200
```

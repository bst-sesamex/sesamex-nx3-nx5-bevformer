# BEVFormer · `bevformer_small_head-a1000`

Multi-camera 3D detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `bevformer_small` · part 3 of 3 (`head`)

Parts in execution order: [`bevformer_small_backbone-a1000`](../../../benchmarks/a1000/bevformer_small_backbone-a1000/bev3d.md) → [`bevformer_small_decoder-a1000`](../../../benchmarks/a1000/bevformer_small_decoder-a1000/bev3d.md) → **`bevformer_small_head-a1000`**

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
| Latency (median) | **10.917 ms** (rounds: 10.836, 10.918, 10.917 ms, 50 inferences per round) |
| Equivalent rate | **91.60 FPS** |
| Probe latency | 10.835 ms |
| NPU memory | 11.1 MiB (weights 1.7 MiB, internal 7.5 MiB, I/O 1.9 MiB) |
| Stability | 440 inferences in 5.01 s, 0 failures |
| `bevformer_small` (each package once) | **200.665 ms / 4.98 FPS** |
| Model UID | `0x71f53ac9` |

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

Directory `model/a1000/bevformer_small_head-a1000/`, compiled from [`conversion/configs/a1000/bevformer_small_head-a1000/bev3d.yaml`](../../../conversion/configs/a1000/bevformer_small_head-a1000/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `bevformer_small_head.ModelGraph.bin` | 764 | `0c17e0b61f391b686349ae730c53a07c82f13d0a8f8cc0ca2e856eb30420b53d` |
| `bevformer_small_head.ModelGraph.bin.txt` | 12,418 | `a504cdc9569dfba1fa195c7456969066bd74fd992cad77815121620756cb5117` |
| `bevformer_small_head.meta` | 17,330 | `316d50964cd4d69f77802a986b00129ae3442b09a9eecf6dc3f5fc2868782f76` |
| `bevformer_small_head.sdag.bin` | 86,272 | `44b86bce8549a4b0d3230bf46b89ceb3457b92e6dec4a39b31f1b65433f4c4ee` |
| `weights.bin` | 1,771,392 | `125185a66ab6e54213a1f9e723d4a22db92b684a3d10ba09aefe27570fd01ff3` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 bevformer_small
sh tools/benchmark.sh bevformer_small --chip a1000
```

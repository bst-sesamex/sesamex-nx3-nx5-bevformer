English | [简体中文](./README_cn.md)

# BEVFormer model conversion

The packages under `model/` are compiled from the configs in `configs/` with the BSTNNX 8.3.1 toolchain (`bstnnx_run`, compiler version `8.3.1-de1720ad`). Training code is not part of this repository.

## Upstream pretrained weights

- Official checkpoints (`bevformer_tiny_epoch_24.pth`, `bevformer_small_epoch_24.pth`, `bevformer_r101_dcn_24ep.pth`): https://github.com/fundamentalvision/BEVFormer/releases

## Steps

1. **Float model.** The float ONNX used for every released package is included under `assets/` and referenced by `model_path` in its config. The scripts below export it again from the upstream checkpoint if needed.
2. **Calibration data.** Calibration data is not included. Place the calibration data in the directory specified by `input_data_set_path` (column *Calibration input* below): images for `image_folder_data_reader`, `.npy` files for `npy_folder_data_reader`. Configs marked *random* use `random_data_reader` and need no data. For split models, the calibration data of a later part is the quantized output of the previous part on the same inputs.
3. **Compile**　Run the following commands from the repository root on a host with BSTNNX 8.3.1.

```bash
cd conversion
bstnnx_run --config configs/a1000/bevformer_base_backbone-a1000/bev3d.yaml
bstnnx_run --config configs/a1000/bevformer_base_decoder-a1000/bev3d.yaml
```

4. **Verify the output**　Test the new package in a separate directory. Keep the distributed files and checksums intact. When publishing a new version, update the packages, configs, checksum records and test reports together.

Paths in the scripts and configs are relative to `conversion/`; the export scripts expect the upstream code, checkpoints and intermediate files under `./work/`. Adjust them to your environment.

## Scripts

- [`feed_bevformer_sb_dh.py`](./feed_bevformer_sb_dh.py): Load BEVFormer small / base checkpoint weights into the exported decoder and head ONNX graphs.
- [`scripts/export_bevformer_sb_fast.py`](./scripts/export_bevformer_sb_fast.py): Export the BEVFormer small / base backbone (ResNet + FPN) to ONNX.

## Configs

| Platform | Package | Config | Float model (`model_path`) | Shipped | Calibration input |
|-|-|-|-|-|-|
| NX-3000-D008-M | `bevformer_base_backbone-a1000` | [configs/a1000/bevformer_base_backbone-a1000/bev3d.yaml](configs/a1000/bevformer_base_backbone-a1000/bev3d.yaml) | `./assets/bevformer_base_backbone/bevformer_base_backbone.onnx` | yes | random |
| NX-3000-D008-M | `bevformer_base_decoder-a1000` | [configs/a1000/bevformer_base_decoder-a1000/bev3d.yaml](configs/a1000/bevformer_base_decoder-a1000/bev3d.yaml) | `./assets/bevformer_base_decoder/bevformer_base_decoder.onnx` | yes | random |
| NX-3000-D008-M | `bevformer_base_head-a1000` | [configs/a1000/bevformer_base_head-a1000/bev3d.yaml](configs/a1000/bevformer_base_head-a1000/bev3d.yaml) | `./assets/bevformer_base_head/bevformer_base_head.onnx` | yes | random |
| NX-5000-D016-M | `bevformer_base_backbone-c1200` | [configs/c1200/bevformer_base_backbone-c1200/bev3d.yaml](configs/c1200/bevformer_base_backbone-c1200/bev3d.yaml) | `./assets/bevformer_base_backbone/bevformer_base_backbone.onnx` | yes | random |
| NX-5000-D016-M | `bevformer_base_decoder-c1200` | [configs/c1200/bevformer_base_decoder-c1200/bev3d.yaml](configs/c1200/bevformer_base_decoder-c1200/bev3d.yaml) | `./assets/bevformer_base_decoder/bevformer_base_decoder.onnx` | yes | random |
| NX-5000-D016-M | `bevformer_base_head-c1200` | [configs/c1200/bevformer_base_head-c1200/bev3d.yaml](configs/c1200/bevformer_base_head-c1200/bev3d.yaml) | `./assets/bevformer_base_head/bevformer_base_head.onnx` | yes | random |
| NX-3000-D008-M | `bevformer_small_backbone-a1000` | [configs/a1000/bevformer_small_backbone-a1000/bev3d.yaml](configs/a1000/bevformer_small_backbone-a1000/bev3d.yaml) | `./assets/bevformer_small_backbone/bevformer_small_backbone.onnx` | yes | random |
| NX-3000-D008-M | `bevformer_small_decoder-a1000` | [configs/a1000/bevformer_small_decoder-a1000/bev3d.yaml](configs/a1000/bevformer_small_decoder-a1000/bev3d.yaml) | `./assets/bevformer_small_decoder/bevformer_small_decoder.onnx` | yes | random |
| NX-3000-D008-M | `bevformer_small_head-a1000` | [configs/a1000/bevformer_small_head-a1000/bev3d.yaml](configs/a1000/bevformer_small_head-a1000/bev3d.yaml) | `./assets/bevformer_small_head/bevformer_small_head.onnx` | yes | random |
| NX-5000-D016-M | `bevformer_small_backbone-c1200` | [configs/c1200/bevformer_small_backbone-c1200/bev3d.yaml](configs/c1200/bevformer_small_backbone-c1200/bev3d.yaml) | `./assets/bevformer_small_backbone/bevformer_small_backbone.onnx` | yes | random |
| NX-5000-D016-M | `bevformer_small_decoder-c1200` | [configs/c1200/bevformer_small_decoder-c1200/bev3d.yaml](configs/c1200/bevformer_small_decoder-c1200/bev3d.yaml) | `./assets/bevformer_small_decoder/bevformer_small_decoder.onnx` | yes | random |
| NX-5000-D016-M | `bevformer_small_head-c1200` | [configs/c1200/bevformer_small_head-c1200/bev3d.yaml](configs/c1200/bevformer_small_head-c1200/bev3d.yaml) | `./assets/bevformer_small_head/bevformer_small_head.onnx` | yes | random |
| NX-3000-D008-M | `bevformer_tiny_backbone-a1000` | [configs/a1000/bevformer_tiny_backbone-a1000/bev3d.yaml](configs/a1000/bevformer_tiny_backbone-a1000/bev3d.yaml) | `./assets/bevformer_tiny_backbone/bevformer_tiny_backbone.onnx` | yes | random |
| NX-3000-D008-M | `bevformer_tiny_decoder-a1000` | [configs/a1000/bevformer_tiny_decoder-a1000/bev3d.yaml](configs/a1000/bevformer_tiny_decoder-a1000/bev3d.yaml) | `./assets/bevformer_tiny_decoder/bevformer_tiny_decoder.onnx` | yes | random |
| NX-3000-D008-M | `bevformer_tiny_head-a1000` | [configs/a1000/bevformer_tiny_head-a1000/bev3d.yaml](configs/a1000/bevformer_tiny_head-a1000/bev3d.yaml) | `./assets/bevformer_tiny_head/bevformer_tiny_head.onnx` | yes | random |
| NX-5000-D016-M | `bevformer_tiny_backbone-c1200` | [configs/c1200/bevformer_tiny_backbone-c1200/bev3d.yaml](configs/c1200/bevformer_tiny_backbone-c1200/bev3d.yaml) | `./assets/bevformer_tiny_backbone/bevformer_tiny_backbone.onnx` | yes | random |
| NX-5000-D016-M | `bevformer_tiny_encoder_preprocess-c1200` | [configs/c1200/bevformer_tiny_encoder_preprocess-c1200/bev3d.yaml](configs/c1200/bevformer_tiny_encoder_preprocess-c1200/bev3d.yaml) | `./assets/bevformer_tiny_encoder_preprocess/bevformer_tiny_encoder_preprocess.onnx` | yes | random |
| NX-5000-D016-M | `bevformer_tiny_encoder_downsample-c1200` | [configs/c1200/bevformer_tiny_encoder_downsample-c1200/bev3d.yaml](configs/c1200/bevformer_tiny_encoder_downsample-c1200/bev3d.yaml) | `./assets/bevformer_tiny_encoder_downsample/bevformer_tiny_encoder_downsample.onnx` | yes | random |
| NX-5000-D016-M | `bevformer_tiny_decoder-c1200` | [configs/c1200/bevformer_tiny_decoder-c1200/bev3d.yaml](configs/c1200/bevformer_tiny_decoder-c1200/bev3d.yaml) | `./assets/bevformer_tiny_decoder/bevformer_tiny_decoder.onnx` | yes | random |
| NX-5000-D016-M | `bevformer_tiny_head-c1200` | [configs/c1200/bevformer_tiny_head-c1200/bev3d.yaml](configs/c1200/bevformer_tiny_head-c1200/bev3d.yaml) | `./assets/bevformer_tiny_head/bevformer_tiny_head.onnx` | yes | random |

## Input format

`Quant.inputs[].image_process_config` in each config defines the color conversion, mean and scale that the compiled model applies on the NPU. The runtimes feed the raw planar uint8 image described by the package `.meta`; they must not repeat these steps.

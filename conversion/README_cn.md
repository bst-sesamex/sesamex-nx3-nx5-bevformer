[English](./README.md) | 简体中文

# BEVFormer 模型转换

`model/` 下的模型包由 `configs/` 中的配置经 BSTNNX 8.3.1 工具链（`bstnnx_run`，编译器版本 `8.3.1-de1720ad`）编译得到。训练代码不包含在本仓库中。

## 上游预训练权重下载

- 官方预训练权重（`bevformer_tiny_epoch_24.pth`、`bevformer_small_epoch_24.pth`、`bevformer_r101_dcn_24ep.pth`）：https://github.com/fundamentalvision/BEVFormer/releases

## 步骤

1. **浮点模型**：每个发布模型包所用的浮点 ONNX 都在 `assets/` 下，配置中的 `model_path` 指向它。需要时可用下列脚本从上游权重重新导出。
2. **校准数据**：校准数据不随仓库提供，请自行准备，放到配置中 `input_data_set_path` 指定的目录（见下表“校准输入”列）：`image_folder_data_reader` 用图像，`npy_folder_data_reader` 用 `.npy` 文件。标为“随机”的配置使用 `random_data_reader`，不需要数据。分段模型的后续段，校准数据是前一段对同一批输入的量化输出。
3. **编译**　在已安装 BSTNNX 8.3.1 的主机环境中，从仓库根目录执行以下命令。

```bash
cd conversion
bstnnx_run --config configs/a1000/bevformer_base_backbone-a1000/bev3d.yaml
bstnnx_run --config configs/a1000/bevformer_base_decoder-a1000/bev3d.yaml
```

4. **验证产物**　将新生成的模型包保存在独立目录中验证，保留发布包及原始校验值。维护者发布新版本时再一起更新模型、配置、校验清单和测试报告。

脚本与配置中的路径均相对于 `conversion/`；导出脚本默认上游代码、权重与中间文件位于 `./work/`，请按实际环境调整。

## 脚本

- [`feed_bevformer_sb_dh.py`](./feed_bevformer_sb_dh.py)：将 BEVFormer small / base 权重写入导出的 decoder 与 head ONNX。
- [`scripts/export_bevformer_sb_fast.py`](./scripts/export_bevformer_sb_fast.py)：导出 BEVFormer small / base 的 backbone（ResNet + FPN）ONNX。

## 编译配置

| 平台 | 包目录 | 配置 | 浮点模型（`model_path`） | 随附 | 校准输入 |
|-|-|-|-|-|-|
| NX-3000-D008-M | `bevformer_base_backbone-a1000` | [configs/a1000/bevformer_base_backbone-a1000/bev3d.yaml](configs/a1000/bevformer_base_backbone-a1000/bev3d.yaml) | `./assets/bevformer_base_backbone/bevformer_base_backbone.onnx` | 是 | 随机 |
| NX-3000-D008-M | `bevformer_base_decoder-a1000` | [configs/a1000/bevformer_base_decoder-a1000/bev3d.yaml](configs/a1000/bevformer_base_decoder-a1000/bev3d.yaml) | `./assets/bevformer_base_decoder/bevformer_base_decoder.onnx` | 是 | 随机 |
| NX-3000-D008-M | `bevformer_base_head-a1000` | [configs/a1000/bevformer_base_head-a1000/bev3d.yaml](configs/a1000/bevformer_base_head-a1000/bev3d.yaml) | `./assets/bevformer_base_head/bevformer_base_head.onnx` | 是 | 随机 |
| NX-5000-D016-M | `bevformer_base_backbone-c1200` | [configs/c1200/bevformer_base_backbone-c1200/bev3d.yaml](configs/c1200/bevformer_base_backbone-c1200/bev3d.yaml) | `./assets/bevformer_base_backbone/bevformer_base_backbone.onnx` | 是 | 随机 |
| NX-5000-D016-M | `bevformer_base_decoder-c1200` | [configs/c1200/bevformer_base_decoder-c1200/bev3d.yaml](configs/c1200/bevformer_base_decoder-c1200/bev3d.yaml) | `./assets/bevformer_base_decoder/bevformer_base_decoder.onnx` | 是 | 随机 |
| NX-5000-D016-M | `bevformer_base_head-c1200` | [configs/c1200/bevformer_base_head-c1200/bev3d.yaml](configs/c1200/bevformer_base_head-c1200/bev3d.yaml) | `./assets/bevformer_base_head/bevformer_base_head.onnx` | 是 | 随机 |
| NX-3000-D008-M | `bevformer_small_backbone-a1000` | [configs/a1000/bevformer_small_backbone-a1000/bev3d.yaml](configs/a1000/bevformer_small_backbone-a1000/bev3d.yaml) | `./assets/bevformer_small_backbone/bevformer_small_backbone.onnx` | 是 | 随机 |
| NX-3000-D008-M | `bevformer_small_decoder-a1000` | [configs/a1000/bevformer_small_decoder-a1000/bev3d.yaml](configs/a1000/bevformer_small_decoder-a1000/bev3d.yaml) | `./assets/bevformer_small_decoder/bevformer_small_decoder.onnx` | 是 | 随机 |
| NX-3000-D008-M | `bevformer_small_head-a1000` | [configs/a1000/bevformer_small_head-a1000/bev3d.yaml](configs/a1000/bevformer_small_head-a1000/bev3d.yaml) | `./assets/bevformer_small_head/bevformer_small_head.onnx` | 是 | 随机 |
| NX-5000-D016-M | `bevformer_small_backbone-c1200` | [configs/c1200/bevformer_small_backbone-c1200/bev3d.yaml](configs/c1200/bevformer_small_backbone-c1200/bev3d.yaml) | `./assets/bevformer_small_backbone/bevformer_small_backbone.onnx` | 是 | 随机 |
| NX-5000-D016-M | `bevformer_small_decoder-c1200` | [configs/c1200/bevformer_small_decoder-c1200/bev3d.yaml](configs/c1200/bevformer_small_decoder-c1200/bev3d.yaml) | `./assets/bevformer_small_decoder/bevformer_small_decoder.onnx` | 是 | 随机 |
| NX-5000-D016-M | `bevformer_small_head-c1200` | [configs/c1200/bevformer_small_head-c1200/bev3d.yaml](configs/c1200/bevformer_small_head-c1200/bev3d.yaml) | `./assets/bevformer_small_head/bevformer_small_head.onnx` | 是 | 随机 |
| NX-3000-D008-M | `bevformer_tiny_backbone-a1000` | [configs/a1000/bevformer_tiny_backbone-a1000/bev3d.yaml](configs/a1000/bevformer_tiny_backbone-a1000/bev3d.yaml) | `./assets/bevformer_tiny_backbone/bevformer_tiny_backbone.onnx` | 是 | 随机 |
| NX-3000-D008-M | `bevformer_tiny_decoder-a1000` | [configs/a1000/bevformer_tiny_decoder-a1000/bev3d.yaml](configs/a1000/bevformer_tiny_decoder-a1000/bev3d.yaml) | `./assets/bevformer_tiny_decoder/bevformer_tiny_decoder.onnx` | 是 | 随机 |
| NX-3000-D008-M | `bevformer_tiny_head-a1000` | [configs/a1000/bevformer_tiny_head-a1000/bev3d.yaml](configs/a1000/bevformer_tiny_head-a1000/bev3d.yaml) | `./assets/bevformer_tiny_head/bevformer_tiny_head.onnx` | 是 | 随机 |
| NX-5000-D016-M | `bevformer_tiny_backbone-c1200` | [configs/c1200/bevformer_tiny_backbone-c1200/bev3d.yaml](configs/c1200/bevformer_tiny_backbone-c1200/bev3d.yaml) | `./assets/bevformer_tiny_backbone/bevformer_tiny_backbone.onnx` | 是 | 随机 |
| NX-5000-D016-M | `bevformer_tiny_encoder_preprocess-c1200` | [configs/c1200/bevformer_tiny_encoder_preprocess-c1200/bev3d.yaml](configs/c1200/bevformer_tiny_encoder_preprocess-c1200/bev3d.yaml) | `./assets/bevformer_tiny_encoder_preprocess/bevformer_tiny_encoder_preprocess.onnx` | 是 | 随机 |
| NX-5000-D016-M | `bevformer_tiny_encoder_downsample-c1200` | [configs/c1200/bevformer_tiny_encoder_downsample-c1200/bev3d.yaml](configs/c1200/bevformer_tiny_encoder_downsample-c1200/bev3d.yaml) | `./assets/bevformer_tiny_encoder_downsample/bevformer_tiny_encoder_downsample.onnx` | 是 | 随机 |
| NX-5000-D016-M | `bevformer_tiny_decoder-c1200` | [configs/c1200/bevformer_tiny_decoder-c1200/bev3d.yaml](configs/c1200/bevformer_tiny_decoder-c1200/bev3d.yaml) | `./assets/bevformer_tiny_decoder/bevformer_tiny_decoder.onnx` | 是 | 随机 |
| NX-5000-D016-M | `bevformer_tiny_head-c1200` | [configs/c1200/bevformer_tiny_head-c1200/bev3d.yaml](configs/c1200/bevformer_tiny_head-c1200/bev3d.yaml) | `./assets/bevformer_tiny_head/bevformer_tiny_head.onnx` | 是 | 随机 |

## 输入格式

各配置中的 `Quant.inputs[].image_process_config` 定义了编译后模型在 NPU 上执行的颜色转换、均值与缩放。运行时按包内 `.meta` 描述送入原始的平面 uint8 图像，不能重复这些步骤。

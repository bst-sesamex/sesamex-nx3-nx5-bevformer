import torch, torch.nn as nn, torch.nn.functional as F, onnx
from pathlib import Path

class CaffeBottleneck(nn.Module):
    def __init__(self, in_c, mid_c, stride=1, downsample=None):
        super().__init__()
        self.conv1 = nn.Conv2d(in_c, mid_c, 1, stride=stride, bias=False)
        self.bn1 = nn.BatchNorm2d(mid_c)
        self.conv2 = nn.Conv2d(mid_c, mid_c, 3, stride=1, padding=1, bias=False)
        self.bn2 = nn.BatchNorm2d(mid_c)
        self.conv3 = nn.Conv2d(mid_c, mid_c * 4, 1, stride=1, bias=False)
        self.bn3 = nn.BatchNorm2d(mid_c * 4)
        self.downsample = downsample
    def forward(self, x):
        identity = x if self.downsample is None else self.downsample(x)
        out = F.relu(self.bn1(self.conv1(x)), inplace=True)
        out = F.relu(self.bn2(self.conv2(out)), inplace=True)
        out = self.bn3(self.conv3(out))
        return F.relu(out + identity, inplace=True)

class ResNet101Caffe(nn.Module):
    def __init__(self, out_indices=(3,)):
        super().__init__()
        self.out_indices = out_indices
        self.conv1 = nn.Conv2d(3, 64, 7, stride=2, padding=3, bias=False)
        self.bn1 = nn.BatchNorm2d(64)
        self.maxpool = nn.MaxPool2d(3, stride=2, padding=1)
        self.layer1 = self._make_layer(64, 64, 3, 1)
        self.layer2 = self._make_layer(256, 128, 4, 2)
        self.layer3 = self._make_layer(512, 256, 23, 2)
        self.layer4 = self._make_layer(1024, 512, 3, 2)
    def _make_layer(self, in_c, mid_c, blocks, stride):
        ds = nn.Sequential(nn.Conv2d(in_c, mid_c*4, 1, stride=stride, bias=False), nn.BatchNorm2d(mid_c*4)) if (stride!=1 or in_c!=mid_c*4) else None
        layers = [CaffeBottleneck(in_c, mid_c, stride, ds)]
        for _ in range(1, blocks):
            layers.append(CaffeBottleneck(mid_c*4, mid_c, 1, None))
        return nn.Sequential(*layers)
    def forward(self, x):
        x = self.maxpool(F.relu(self.bn1(self.conv1(x)), inplace=True))
        outs = []
        for idx, layer in enumerate((self.layer1, self.layer2, self.layer3, self.layer4)):
            x = layer(x)
            if idx in self.out_indices:
                outs.append(x)
        return outs

class SimpleFPN(nn.Module):
    def __init__(self, in_channels, out_channels=256, num_outs=1):
        super().__init__()
        self.num_outs = num_outs
        self.lateral_convs = nn.ModuleList([nn.ModuleDict({"conv": nn.Conv2d(c, out_channels, 1)}) for c in in_channels])
        self.fpn_convs = nn.ModuleList([nn.ModuleDict({"conv": nn.Conv2d(out_channels, out_channels, 3, stride=(2 if i>=len(in_channels) else 1), padding=1)}) for i in range(num_outs)])
    def forward(self, feats):
        laterals = [lc["conv"](f) for lc, f in zip(self.lateral_convs, feats)]
        for i in range(len(laterals)-1, 0, -1):
            laterals[i-1] = laterals[i-1] + F.interpolate(laterals[i], size=laterals[i-1].shape[2:], mode="nearest")
        outs = [self.fpn_convs[i]["conv"](laterals[i]) for i in range(len(laterals))]
        if self.num_outs > len(outs):
            outs.append(self.fpn_convs[len(outs)]["conv"](F.relu(outs[-1])))
        return tuple(outs)

class BEVFormerBackboneFPN(nn.Module):
    def __init__(self, variant):
        super().__init__()
        if variant == "small":
            self.img_backbone = ResNet101Caffe((3,))
            self.img_neck = SimpleFPN([2048], 256, 1)
        else:
            self.img_backbone = ResNet101Caffe((1, 2, 3))
            self.img_neck = SimpleFPN([512, 1024, 2048], 256, 4)
    def forward(self, x):
        return self.img_neck(self.img_backbone(x))

out_dir = Path("./work/model/BEVFORMER_SB/onnx")
out_dir.mkdir(parents=True, exist_ok=True)
for var, ckpt, hw, outs in [
    ("small", "./work/pretrained/75_bevformer/bevformer_small_epoch_24.pth", (480, 800), ["fpn_0"]),
    ("base", "./work/pretrained/75_bevformer/bevformer_r101_dcn_24ep.pth", (480, 800), ["fpn_0", "fpn_1", "fpn_2", "fpn_3"]),
]:
    sd = torch.load(ckpt, map_location="cpu")["state_dict"]
    stud_sd = {k: v for k, v in sd.items() if (k.startswith("img_backbone.") or k.startswith("img_neck.")) and "conv_offset" not in k}
    m = BEVFormerBackboneFPN(var).eval()
    miss, unexp = m.load_state_dict(stud_sd, strict=False)
    print(f"BEVFormer-{var}: loaded pure-Conv R101+FPN (miss={len(miss)} unexp={len(unexp)})", flush=True)
    onnx_p = str(out_dir / f"bevformer_{var}_backbone.onnx")
    torch.onnx.export(m, torch.randn(1, 3, hw[0], hw[1]), onnx_p, input_names=["image"], output_names=outs, opset_version=17, do_constant_folding=True)
    onnx.checker.check_model(onnx.load(onnx_p))
    print(f"  Exported {onnx_p} [1,3,{hw[0]},{hw[1]}]", flush=True)

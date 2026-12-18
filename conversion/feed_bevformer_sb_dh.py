import numpy as np
import onnx
from onnx import numpy_helper
import onnxruntime as ort
import torch
from pathlib import Path

BASE_ONNX = Path("./work/model/BEVFORMER/onnx")
OUT_DIR = Path("./work/conv_831_extra/bevformer_sb")

def map_weight(name: str, shape: list, sd: dict):
    # Direct match
    if name in sd:
        arr = sd[name].detach().cpu().numpy()
        if list(arr.shape) == shape or arr.size == int(np.prod(shape)):
            return arr.reshape(shape)
    # .conv.weight / .conv.bias -> .weight / .bias
    alt = name.replace(".conv.weight", ".weight").replace(".conv.bias", ".bias")
    alt = alt.replace(".transformer.reg_branches.", ".reg_branches.")
    if alt in sd:
        arr = sd[alt].detach().cpu().numpy()
        if arr.size == int(np.prod(shape)):
            return arr.reshape(shape)
    # MultiheadAttention in_proj_weight / in_proj_bias split into query_proj / key_proj / value_proj
    for idx, proj in enumerate(("query_proj", "key_proj", "value_proj")):
        if f".{proj}." in name:
            prefix = name.split(f".{proj}.")[0]
            suf = "weight" if name.endswith(".weight") else "bias"
            k = f"{prefix}.attn.in_proj_{suf}"
            if k in sd:
                arr = sd[k].detach().cpu().numpy()
                chunk = np.split(arr, 3, axis=0)[idx]
                if chunk.size == int(np.prod(shape)):
                    return chunk.reshape(shape)
    if ".out_proj." in name:
        prefix = name.split(".out_proj.")[0]
        suf = "weight" if name.endswith(".weight") else "bias"
        k = f"{prefix}.attn.out_proj.{suf}"
        if k in sd:
            arr = sd[k].detach().cpu().numpy()
            if arr.size == int(np.prod(shape)):
                return arr.reshape(shape)
    return None

for var, ckpt in [
    ("small", "./work/pretrained/75_bevformer/bevformer_small_epoch_24.pth"),
    ("base", "./work/pretrained/75_bevformer/bevformer_r101_dcn_24ep.pth"),
]:
    sd = torch.load(ckpt, map_location="cpu")
    if "state_dict" in sd:
        sd = sd["state_dict"]
    for part in ("decoder", "head"):
        m = onnx.load(str(BASE_ONNX / f"bevformer_tiny_{part}.onnx"))
        matched = skipped = 0
        for init in m.graph.initializer:
            if not init.name.startswith("pts_bbox_head."):
                continue
            arr = map_weight(init.name, list(init.dims), sd)
            if arr is not None:
                init.CopyFrom(numpy_helper.from_array(arr.astype(np.float32), name=init.name))
                matched += 1
            else:
                skipped += 1
        out_p = OUT_DIR / f"bevformer_{var}_{part}.onnx"
        onnx.save(m, str(out_p))
        onnx.checker.check_model(onnx.load(str(out_p)))
        # ORT smoke forward
        sess = ort.InferenceSession(str(out_p), providers=["CPUExecutionProvider"])
        feeds = {i.name: np.zeros([d if isinstance(d, int) and d > 0 else 1 for d in i.shape], dtype=np.float32) for i in sess.get_inputs()}
        outs = sess.run(None, feeds)
        print(f"[OK] bevformer_{var}_{part}.onnx: matched={matched}, skipped_const={skipped}, ORT outputs={len(outs)}")

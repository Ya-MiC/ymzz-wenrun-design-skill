#!/usr/bin/env python3
"""Build multi-channel colour assets from the existing tokens and loop neutrals.

Every colour below is copied from assets/tokens/tokens.css or measured in
Ya-MiC/ymzz-loop product@030f69b site/style.css. Nothing is invented here.
Conversions (RGB 0-255, linear sRGB, naive CMYK, HSL, Sculta 0..1 sRGB) are
computed by this script. CMYK is the uncalibrated formula, not an ICC proof.

Outputs (assets/channels/):
  palette.json            machine-readable palette with every conversion
  palette-table.md        the same table, for reading
  wenrun-palette.ase      Adobe Swatch Exchange (Photoshop / Illustrator)
  wenrun-palette-v1.aco   Photoshop colour swatches, version 1
  wenrun-palette-v2.aco   Photoshop colour swatches, version 2 (with names)
  figma-variables.json    W3C design-tokens style JSON for Figma variable import
  blender_wenrun_palette.py  creates one Principled material per colour
  sculta_wenrun_palette.sculptra  one swatch tile per colour (Sculta-Pipe)

Run: python3 scripts/build_channel_assets.py [--check]
  --check regenerates in memory and fails if a committed file differs.
"""

from __future__ import annotations

import colorsys
import json
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/channels"

# (id, name, hex, group, source)
COLOURS = [
    ("cloud-paper", "雲箋·暖紙白", "F8F6EF", "雲箋", "tokens.css:13"),
    ("cloud-sky", "雲箋·淺天空藍", "B9DDF1", "雲箋", "tokens.css:14"),
    ("cloud-pink", "雲箋·荷花粉", "F4DDE7", "雲箋", "tokens.css:15"),
    ("cloud-violet", "雲箋·淡紫", "CDBFE0", "雲箋", "tokens.css:16"),
    ("earth-oat", "陶土·燕麥米", "E8E3CC", "陶土", "tokens.css:25"),
    ("earth-sage", "陶土·鼠尾草綠", "B7C8A8", "陶土", "tokens.css:26"),
    ("earth-linen", "陶土·亞麻金", "CBBF9E", "陶土", "tokens.css:27"),
    ("earth-cocoa", "陶土·可可棕", "A38E7A", "陶土", "tokens.css:28"),
    ("dusk-paper", "暮靄·紙", "E6E1D5", "暮靄", "tokens.css:19"),
    ("dusk-blue", "暮靄·藍", "7C9DB5", "暮靄", "tokens.css:20"),
    ("dusk-pink", "暮靄·粉", "B394A3", "暮靄", "tokens.css:21"),
    ("dusk-violet", "暮靄·紫", "93879F", "暮靄", "tokens.css:22"),
    ("wood-oat", "暮林·米", "D9D3C0", "暮林", "tokens.css:33"),
    ("wood-sage", "暮林·綠", "7E8E6F", "暮林", "tokens.css:34"),
    ("wood-linen", "暮林·亞麻", "9E9073", "暮林", "tokens.css:35"),
    ("wood-cocoa", "暮林·可可（填充）", "7C6B59", "暮林", "tokens.css:36"),
    ("wood-cocoa-text", "暮林·可可文字（派生）", "9D8A76", "暮林", "tokens.css:37"),
    ("cloud-violet-deep", "深藤紫（提案·未鎖定）", "75589D", "提案", "tokens.css:43"),
    ("ink-1", "墨一·正文", "3D3833", "中性", "tokens.css:47"),
    ("ink-2", "墨二·次要", "6E675E", "中性", "tokens.css:48"),
    ("ink-3", "墨三·佔位/禁用", "9C948A", "中性", "tokens.css:49"),
    ("dark-bg-0", "暗色暖黑底", "1F1B16", "中性", "tokens.css:92"),
    ("dark-bg-1", "暗色面一", "2A241D", "中性", "tokens.css:93"),
    ("dark-bg-2", "暗色面二", "352E25", "中性", "tokens.css:94"),
    ("dark-bg-3", "暗色面三", "423A2F", "中性", "tokens.css:95"),
    ("dark-ink-2", "暗色次要文字", "B3AC9F", "中性", "tokens.css:97"),
    ("dark-ink-3", "暗色佔位", "7A7268", "中性", "tokens.css:98"),
    ("loop-ground-cloud", "loop 淺底·雲箋", "F1ECE0", "loop 中性", "loop style.css:1103"),
    ("loop-paper-earth", "loop 紙色·陶土", "F1ECDC", "loop 中性", "loop style.css:1114"),
    ("loop-ground-wood", "loop 暗底·暮林", "2F2A22", "loop 中性", "loop style.css:1130"),
    ("loop-panel-wood", "loop 暗卡·暮林", "3A3329", "loop 中性", "loop style.css:1130"),
]

# Footer swatch order in loop (site/index.html:708-711)
FOOTER_ORDER = ["B9DDF1", "F4DDE7", "F8F6EF", "CDBFE0", "B7C8A8", "E8E3CC", "CBBF9E", "A38E7A"]


def rgb255(h):
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def lin(c):
    v = c / 255
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def cmyk(r, g, b):
    R, G, B = r / 255, g / 255, b / 255
    k = 1 - max(R, G, B)
    if k >= 1:
        return (0, 0, 0, 100)
    c = (1 - R - k) / (1 - k)
    m = (1 - G - k) / (1 - k)
    y = (1 - B - k) / (1 - k)
    return tuple(round(x * 100) for x in (c, m, y, k))


def hsl(r, g, b):
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    return round(h * 360), round(s * 100), round(l * 100)


def records():
    out = []
    for cid, name, h, group, src in COLOURS:
        r, g, b = rgb255(h)
        out.append({
            "id": cid, "name": name, "group": group, "source": src,
            "hex": "#" + h.upper(),
            "rgb": [r, g, b],
            "srgb01": [round(r / 255, 4), round(g / 255, 4), round(b / 255, 4)],
            "linear": [round(lin(r), 4), round(lin(g), 4), round(lin(b), 4)],
            "cmyk_naive": list(cmyk(r, g, b)),
            "hsl": list(hsl(r, g, b)),
        })
    return out


def ase(recs):
    blocks = []
    groups = []
    for rec in recs:
        if rec["group"] not in groups:
            groups.append(rec["group"])
    for gname in groups:
        nm = (gname + "\0").encode("utf-16-be")
        blocks.append(struct.pack(">HI", 0xC001, 2 + len(nm)) + struct.pack(">H", len(gname) + 1) + nm)
        for rec in recs:
            if rec["group"] != gname:
                continue
            nm = (rec["name"] + "\0").encode("utf-16-be")
            body = struct.pack(">H", len(rec["name"]) + 1) + nm + b"RGB "
            body += struct.pack(">fff", *[c / 255 for c in rec["rgb"]])
            body += struct.pack(">H", 2)
            blocks.append(struct.pack(">HI", 0x0001, len(body)) + body)
        blocks.append(struct.pack(">HI", 0xC002, 0))
    return b"ASEF" + struct.pack(">HHI", 1, 0, len(blocks)) + b"".join(blocks)


def aco_v1(recs):
    out = struct.pack(">HH", 1, len(recs))
    for rec in recs:
        r, g, b = rec["rgb"]
        out += struct.pack(">HHHHH", 0, round(r * 257), round(g * 257), round(b * 257), 0)
    return out


def aco_v2(recs):
    out = struct.pack(">HH", 2, len(recs))
    for rec in recs:
        r, g, b = rec["rgb"]
        nm = (rec["name"] + "\0").encode("utf-16-be")
        out += struct.pack(">HHHHH", 0, round(r * 257), round(g * 257), round(b * 257), 0)
        out += struct.pack(">II", 0, len(rec["name"]) + 1) + nm
    return out


def figma(recs):
    groups = {}
    for rec in recs:
        groups.setdefault(rec["group"], {})[rec["id"]] = {
            "$type": "color",
            "$value": {"colorSpace": "srgb", "components": [round(c / 255, 4) for c in rec["rgb"]], "hex": rec["hex"]},
            "$description": rec["name"] + " · " + rec["source"],
        }
    return {"wenrun": groups}


def table(recs):
    lines = [
        "<!-- Generated by scripts/build_channel_assets.py. Do not edit by hand. -->",
        "# 多渠道色值換算表（由腳本計算）",
        "",
        "來源：assets/tokens/tokens.css 與 ymzz-loop product@030f69b site/style.css。CMYK 是無 ICC 的公式換算，只作參考，印刷前要用目標印廠的 ICC 重新分色。線性值是 Blender 的 Base Color 輸入（scene-linear）。",
        "",
        "| 名稱 | Hex | RGB 0–255 | sRGB 0–1（Sculta） | 線性 RGB（Blender） | CMYK %（公式） | HSL | 來源 |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in recs:
        lines.append(
            "| " + r["name"] + " | " + r["hex"] + " | " + ", ".join(map(str, r["rgb"])) + " | "
            + ", ".join("%.4f" % v for v in r["srgb01"]) + " | "
            + ", ".join("%.4f" % v for v in r["linear"]) + " | "
            + ", ".join(map(str, r["cmyk_naive"])) + " | " + ", ".join(map(str, r["hsl"])) + " | " + r["source"] + " |"
        )
    lines += ["", "頁尾 8 色點順序（loop site/index.html:708-711）：" + " ".join("#" + h for h in FOOTER_ORDER), ""]
    return "\n".join(lines)


def blender_script(recs):
    rows = ",\n".join(
        '    ("wenrun/%s", (%r, %r, %r, 1.0), "%s")' % (r["id"], r["linear"][0], r["linear"][1], r["linear"][2], r["hex"])
        for r in recs
    )
    return '''# SPDX-License-Identifier: MIT
# Generated by scripts/build_channel_assets.py. Do not edit by hand.
# Creates one Principled BSDF material per wenrun colour, plus a swatch grid.
# Base Color is scene-linear. The linear values are precomputed from the hex.
# Run:  blender --background --python assets/channels/blender_wenrun_palette.py
#   or add:  -- --save wenrun-palette.blend
import sys

PALETTE = [
''' + rows + '''
]


def make_materials():
    import bpy
    mats = []
    for name, lin, hx in PALETTE:
        m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
        m.use_nodes = True
        bsdf = m.node_tree.nodes.get("Principled BSDF")
        bsdf.inputs["Base Color"].default_value = lin
        bsdf.inputs["Metallic"].default_value = 0.0
        bsdf.inputs["Roughness"].default_value = 0.6  # matte paper look; derived, not a token
        m.diffuse_color = lin
        m["wenrun_hex"] = hx
        mats.append(m)
    return mats


def make_grid(mats, cols=6, size=1.0, gap=0.15):
    import bpy
    for i, m in enumerate(mats):
        x = (i % cols) * (size + gap)
        y = -(i // cols) * (size + gap)
        bpy.ops.mesh.primitive_plane_add(size=size, location=(x, y, 0))
        ob = bpy.context.active_object
        ob.name = "swatch_" + m.name.split("/")[-1]
        ob.data.materials.append(m)


def main():
    import bpy
    mats = make_materials()
    make_grid(mats)
    bpy.context.scene.view_settings.view_transform = "Standard"  # keep brand hex exact
    print("wenrun materials:", len(mats))
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if "--save" in argv:
        bpy.ops.wm.save_as_mainfile(filepath=argv[argv.index("--save") + 1])


if __name__ == "__main__":
    main()
'''


def sculta_script(recs):
    lines = [
        "# SPDX-License-Identifier: MIT",
        "# Generated by scripts/build_channel_assets.py. Do not edit by hand.",
        "# Wenrun palette swatch tiles. Sculta mat() colours are display sRGB 0..1",
        "# and are converted to linear automatically on .glb export.",
        "# Run: sculta eval --scene --out palette.glb --out palette.3mf --render palette.png <this file>",
        'units("mm")',
    ]
    for i, r in enumerate(recs):
        x = (i % 6) * 24
        y = -(i // 6) * 24
        s = ", ".join("%.4f" % v for v in r["srgb01"])
        lines.append("# " + r["name"] + " " + r["hex"])
        lines.append('swatch_%s = box(20, 20, 3) | mat("wenrun_%s", color=(%s), roughness=0.6) | move(%d, %d, 0)' % (r["id"].replace("-", "_"), r["id"], s, x, y))
    lines.append("")
    return "\n".join(lines)


def build():
    recs = records()
    return {
        "palette.json": (json.dumps({"source": "assets/tokens/tokens.css + ymzz-loop product@030f69b", "colours": recs, "footer_order": FOOTER_ORDER}, ensure_ascii=False, indent=2) + "\n").encode(),
        "palette-table.md": table(recs).encode(),
        "wenrun-palette.ase": ase(recs),
        "wenrun-palette-v1.aco": aco_v1(recs),
        "wenrun-palette-v2.aco": aco_v2(recs),
        "figma-variables.json": (json.dumps(figma(recs), ensure_ascii=False, indent=2) + "\n").encode(),
        "blender_wenrun_palette.py": blender_script(recs).encode(),
        "sculta_wenrun_palette.sculta": sculta_script(recs).encode(),
    }


def main():
    files = build()
    if "--check" in sys.argv:
        bad = [n for n, b in files.items() if not (OUT / n).exists() or (OUT / n).read_bytes() != b]
        if bad:
            print("channel assets out of date:", bad)
            return 1
        print("channel assets match generator")
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    for n, b in files.items():
        (OUT / n).write_bytes(b)
        print(n, len(b))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

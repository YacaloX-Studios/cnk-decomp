# Asset Extraction Pipeline - Crash Nitro Kart (PS2)

This document describes the working extraction implementation for meshes, textures, and animations from the game's IGB v5 files. It complements `01_FORMATS.md` (binary format) and describes the actual tools in `tools/`.

```
ALL_ASSETS/ps2/gfx/*.igb
        |
        |  tools/igb_lib.py (parser + decoders)
        v
   tools/export_all.py ---> exported/<category>/<name>/
                              +-- <name>_geoN.obj      (one mesh per geometry)
                              +-- <name>.mtl           (materials -> PNG)
                              +-- <name>.animations.json (keyframes)
                              `-- textures/*.png
```

---

## 1. Tools

| File | Purpose |
|------|---------|
| `tools/igb_lib.py` | Main library: IGB v5 parser, `IGB` class, mesh/texture/animation/string extraction, OBJ/MTL export, texture decoder |
| `tools/export_all.py` | Batch exporter for `gfc_extracted` / asset trees -> `exported/` |
| `tools/extract_geometry.py` | Standalone geometry extraction utility (uses `igb_lib.IGB`) |
| `tools/extract_gfc.py` | GFC/GOB extractor and STBL frame index |
| `tools/convert_music.py` | Converts `MUSIC/` and `VOICE/` (VAGp) to WAV -> `converted/audio/` |
| `tools/convert_videos.py` | Converts `VIDEO/` (SFD/MPEG-PS) to MP4 via ffmpeg -> `converted/video/` |

---

## 2. IGB v5 Parser

The `IGB(data)` class parses the full file following the layout documented in `01_FORMATS.md` (48-byte header, meta-fields, structs, refs, objects, and static data blocks).

Key implementation details:

- **Fields by type, not by slot.** A field's slot can change between files, so `decode_fields()` and `get_field(obj, slot)` resolve against the struct definition (`igb.structs[id].fields`), not fixed positions. Types are recognized by meta-field name (`igVec3fMetaField`, `igMemoryRefMetaField`, etc.).
- **Refs.** Ref-typed fields store an index into the `refs` table. `ref_to_obj()` / `ref_to_data()` / `data_block_for()` map refs to objects or static data blocks.
- **Strings.** `igStringMetaField` encodes `[len:u32][bytes]` aligned to 4 bytes; `igStringObj` stores its content in a referenced data block.

### Quick usage

```python
import sys; sys.path.insert(0, 'tools')
from igb_lib import IGB

igb = IGB(open('gfc_extracted/ps2/gfx/chars/ncortex.igb','rb').read())
for mesh in igb.extract_meshes():            # List[Mesh]
    print(mesh.name, len(mesh.verts), len(mesh.faces))
for mat in igb.extract_textures():           # List[Material]
    print(mat.texture_name, mat.width, 'x', mat.height, hex(mat.fmt))
for anim in igb.extract_animations():        # List[Animation]
    print(anim.name, round(anim.duration, 3), len(anim.channels), 'channels')
print(igb.extract_strings())                 # List[str] (animation names, etc.)
```

---

## 3. Mesh Extraction

Flow in `IGB.extract_meshes()` -> `_mesh_from_geo()`:

1. **Find geometries.** `find_geometry_attrs()` walks the scene graph from `top_object`. `*List` objects whose slot4 is a MemoryRef to a data block contain sub-refs that are followed recursively (max depth 30). Fallback: scan all objects for `igGeometryAttr1_5` structs.
2. **Per geometry** (`igGeometryAttr1_5`):
   - slot0 = `igVertexData` ref
   - slot1 = `igIndexArray` ref
   - slot2 = `igAppearance` ref
3. **Vertices.** `igVertexData` provides position/UV block refs, counts, strides, and a scale flag. Position is decoded as `float32x3` or `int16x3` (scaled by `1/2048` when flagged). UVs are decoded as `float32x2` or `int16x2` with a per-format scale.
4. **Indices.** `igIndexArray` stores a data block ref and triangle count. Primitive type comes from slot1/slot2 as observed in the CNK files:
   - `4` = explicit triangle list (`count * 3` indexs)
   - `5` = triangle strip (count is the number of resulting triangles)
   Triangle strips are de-stripified with alternating winding; degenerate triangles are discarded.
5. **Materials.** `igAppearance` -> `igMaterial` -> `igImage` resolves the diffuse texture name.

### Known issue (chars)

Most character meshes (`chars/*.igb`) use a 64 KB slot layout whose static data is paged across following GOB frames. Geometry export works when the pages are stitched (`--gob` + `--manifest`). A small subset of files are not real IGB meshes (see `docs/06_IGB_VARIANTS.md`).

---

## 4. Texture Extraction

Flow in `IGB.extract_textures()` / `extract_texture_from_image()`:

1. Find `igImage` objects (`struct name == 'igImage'`).
2. Read dimensions, format, mip levels, names, and the pixel data block ref.
3. Decode the pixel block according to format.

### Supported formats

| Format | ID | Notes |
|--------|----|-------|
| RGBA32 | `0x00/0x03/0x05/0x18/0x21` | 8-bit per channel |
| RGB24 | `0x01` | Expanded to RGBA |
| RGBA16 | `0x02/0x10` | 5-5-5-1 |
| BGR_565 | `0x0E` | 5-6-5 |
| RGB_555 | `0x0F` | 1-5-5-5 |
| I8 | `0x07/0x1A` | 8-bit indexed |
| I4 | `0x08/0x1B` | 4-bit indexed |
| DXT1 | `0x33/0x34` | BC1 |

Palettes (when present) are read from the referenced palette object/block and applied to indexed formats.

---

## 5. Animation Extraction

`IGB.extract_animations()` walks animation databases/animations and exports sampled channels as JSON:

- animation name
- duration / frame rate metadata (when present)
- per-channel keyframes (translation/rotation/scale)

Output is written as `<name>.animations.json` by the batch exporter.

---

## 6. Batch Export

```powershell
python tools/extract_gfc.py ASSETS.GFC ASSETS.GOB gfc_extracted
python tools/export_all.py --gob ASSETS.GOB --manifest gfc_extracted/_manifest.csv
```

`export_all.py` scans extracted `.igb` files, exports OBJ/MTL/PNG/animation JSON per asset, and uses the GOB+manifest pair to stitch paged 64 KB slot data when needed.

## 7. Audio / Video Conversion

```powershell
python tools/convert_music.py
python tools/convert_videos.py
```

- VAGp audio is decoded to WAV.
- SFD/PSM videos are converted with ffmpeg when available.

# Crash Nitro Kart (PS2) Formats

## Overview

Crash Nitro Kart uses a set of proprietary formats developed by Vicarious Visions for its **Velocity** engine. Assets are packed into container files and loaded dynamically.

```
ASSETS.GFC + ASSETS.GOB  ->  STBL  ->  zlib  ->  XML / IGB / VAGp / TGA / PNG
```

---

## 1. ASSETS.GFC (Game File Catalog)

Master index that lists all blocks inside `ASSETS.GOB`.

### Header (24 bytes, big-endian)

| Offset | Size | Type | Description |
|--------|------|------|-------------|
| 0x00   | 4    | u32  | Magic: `0x00008008` |
| 0x04   | 4    | u32  | Size of `ASSETS.GOB` in bytes |
| 0x08   | 4    | u32  | Number of STBL blocks |
| 0x0C   | 4    | u32  | Number of type-A records (named) |
| 0x10   | 4    | u32  | Unknown (`0x0113`) |
| 0x14   | 4    | u32  | GOB offset of the first data block |

> Note: older notes described a 20-byte header and a 12-byte section-1 record layout that does not match the real file. The byte-accurate spec is in `docs/05_GFC_SPEC.md`.

**Status:** Documented; extraction pipeline functional.

---

## 2. ASSETS.GOB (Game Object Bank)

Data container file. It contains STBL blocks aligned to `0x800`-byte DVD sectors.

### STBL block

| Offset | Size | Type | Description |
|--------|------|------|-------------|
| 0x00   | 4    | char[4] | Magic: `STBL` |
| 0x04   | 1    | u8   | Format: `0x7A` = zlib-compressed, `0x30` = raw/uncompressed |
| 0x05   | N    | ...  | Payload (zlib stream or raw bytes) |

Compressed data can span multiple `0x800` blocks. The stored "frame size" in the GFC includes the 5-byte STBL+flag header and a 4-byte `ENBL` trailer (see `docs/05_GFC_SPEC.md`).

### Decompressed payload

The decompressed content is XML or structured text containing:
- Asset file names (`.igb`, `.vag`, `.tga`, `.png`, etc.)
- Asset metadata
- References to other STBL blocks

**Status:** Documented; decompression functional (4,327 STBL frames recovered). The 64 KB IGB variant is not a separate format: its static-data buffers continue in the following STBL frames and are reconstructed with `--gob/--manifest` (see `docs/06_IGB_VARIANTS.md`).

---

## 3. IGB v5 (Intrinsic Geometry Binary)

Primary 3D model format. Used for characters, karts, tracks, hub objects, weapons, and UI.

### Header (48 bytes)

| Offset | Size | Type | Description |
|--------|------|------|-------------|
| 0x00   | 4    | u32  | entryBufSize |
| 0x04   | 4    | u32  | entryCount |
| 0x08   | 4    | u32  | mObjBufSize (MetaObject buffer) |
| 0x0C   | 4    | u32  | mObjCount |
| 0x10   | 4    | u32  | objBufSize (Object data buffer) |
| 0x14   | 4    | u32  | objCount |
| 0x18   | 4    | u32  | mrefBufSize (Memory reference buffer) |
| 0x1C   | 4    | u32  | mrefCount |
| 0x20   | 4    | u32  | mfBufSize (MetaField buffer) |
| 0x24   | 4    | u32  | mfCount |
| 0x28   | 4    | u32  | Magic cookie: `0xFADA` (endianness marker) |
| 0x2C   | 4    | u32  | Version flags (low 16 bits = version, high bits = flags) |

### Version flags

| Bit | Mask | Meaning |
|-----|------|---------|
| 31  | 0x80000000 | Has Info block |
| 30  | 0x40000000 | Has External directories |
| 29  | 0x20000000 | Shared entries |
| 28  | 0x10000000 | Has Memory Pool names |
| 0-15| 0x0000FFFF | Version number (5 = v5) |

### File sections

```
[Header 48 bytes]
[MetaField buffer]     - field type definitions
[Align buffer]         - alignment data
[MetaObject buffer]    - object type definitions
[External dirs]        - (optional) external directories
[Memory pool names]    - (optional)
[Entry buffer]         - entry table
[Info section]         - (optional) info strings
[Object buffer]        - serialized object data
[Memory ref buffer]    - reference data (textures, etc.)
```

### Identified object types (89 types in `crash.igb`)

| Type | Description |
|------|-------------|
| `igSceneInfo` | Scene root |
| `igNode` | Generic scene-graph node |
| `igGeometry` | Geometry (vertexs + triangles) |
| `igVertexData` | Vertex data (position, UV, normals) |
| `igIndexArray` | Triangle index array |
| `igAnimationDatabase` | Animation database |
| `igAnimation` | Individual animation |
| `igTransform` | Position/rotation/scale transform |
| `igAppearance` | Visual appearance (material) |
| `igTexture` | Texture |
| `igSkin` | Skeletal skinning data |
| `igSkeleton` | Bone skeleton |
| `igImage` | Image data |
| `igMaterial` | Material |

### Known object size

`igSkin` has `objSize = 680 bytes`.

**Status:** Parser functional (`tools/igb_lib.py`); 454/483 `.igb` files parse, 313 export geometry.

---

## 4. VAGp (PS2 Audio)

Mono ADPCM audio format used for sound effects and voices.

### Header (48 bytes)

| Offset | Size | Type | Description |
|--------|------|------|-------------|
| 0x00   | 4    | char[4] | Magic: `VAGp` |
| 0x04   | 4    | u32  | Version (big-endian, 3 or 4) |
| 0x08   | 4    | u32  | Reserved |
| 0x0C   | 4    | u32  | Data size in bytes |
| 0x10   | 4    | u32  | Sample rate (Hz) |
| 0x14   | 12   | u8[12] | Reserved |
| 0x20   | 16   | char[16] | Name (null-padded) |
| 0x30   | N    | ...  | ADPCM data (16-byte blocks) |

### ADPCM block (16 bytes -> 28 PCM samples)

```
byte 0:  (predict << 4) | shift
byte 1:  flags (0x00=continue, 0x01=end, 0x02=loop)
bytes 2-15: 14 bytes = 28 nibbles (samples)
```

Decoding (VAG standard):
```
sample = nibble * (1 << shift) + hist1 * c1[predict] + hist2 * c2[predict]
```

**Status:** Documented, decoder functional (`tools/convert_music.py`).

---

## 5. PSM / SFD (PlayStation Movie Format)

FMV video format standard on PS2 (Sony Format Definition).

| Property | Value |
|----------|-------|
| Container | SFD (MPEG-PS variant) |
| Video | MPEG-2, 640x480, 29.97 fps |
| Audio | ADPCM (MPEG-PS private stream) |
| Files | `VIDEO/OPEN.SFD`, `VIDEO/DNAS260.SFD` |

**Status:** Identified. Convertible with ffmpeg (`tools/convert_videos.py`).

---

## 6. CSV (Physics / Gameplay Parameters)

Physics parameters are plain-text CSV files with comments.

| File | Content |
|------|---------|
| `common/physics/kabase.csv` | Base kart parameters |
| `common/physics/kartrepel.csv` | Kart-to-kart repulsion parameters |
| `common/physics/surfparm.csv` | Surface parameters (friction, grip) |
| `common/physics/kp<character>.csv` | Per-character parameters |

Examples: `kpcortex.csv`, `kpcrash.csv`, `kpcoco.csv`, `kpncortex.csv`, etc.

**Status:** Identified; parameters not fully mapped yet.

---

## 7. TGA / PNG (Textures)

Textures extracted from STBL blocks. They can appear as:
- Standalone `.tga` / `.png` files (referenced by name in XML)
- Embedded inside IGB files (in the memory-ref buffer)

**Status:** Extraction functional (standalone and IGB-embedded paths).

---

## 8. MUSY / MUSX (Music)

Music container format from the GameCube version of CNK. Vicarious Visions used
this format across multiple titles (Crash Bandicoot: The Wrath of Cortex, Crash
Nitro Kart, etc.).

| Property | Value |
|----------|-------|
| Magic | `MUSX` (`0x4D555358`) / `MUSY` (variant) |
| Platform | GameCube (original). The PS2 version uses VAGp instead. |
| Endianness | Big-endian (GameCube) |
| Contains | DSP ADPCM audio samples, sequence data |

### Related projects

- [Nisto/libmusyx](https://github.com/Nisto/libmusyx) - library for decoding
  MUSY/MUSX files (GCN Crash / Vicarious Visions titles). Reference for the
  sample/sequence layout.

### Status in this repo

The PS2 version of CNK uses **VAGp** for audio (see section 4), not MUSY/MUSX.
The MUSIC/ directory in this PS2 dump contains VAGp files. MUSX documentation
is kept here as a cross-platform reference in case GCN/Xbox assets are analyzed.

# ASSETS.GFC (Game File Catalog) Format Specification

> **Status:** Documented and implemented (`tools/extract_gfc.py`), with one pending decode area (the 333 "engine hashes", see section 6).
> **Endianness:** big-endian throughout the file.
>
> **Note:** This spec corrects and expands section 1 of `01_FORMATS.md`, which contained errors (20-byte header; 8-byte STBL blocks with padding). The facts below were verified directly against `ASSETS.GFC` (222,968 bytes = 0x366F8) and `ASSETS.GOB` (88,710,144 bytes), and against the IGB parser in `tools/igb_lib.py`.

---

## Overview

`ASSETS.GFC` is the moreter index that lists **4,327** `STBL` blocks inside `ASSETS.GOB`. Each block contains one asset (IGB, PNG, CSV, HKE, VAGp, etc.), optionally zlib-compressed. The GFC does not store asset bytes; it stores:

* the block count and GOB size in the header (24 bytes);
* a **moreter record table** of 12-byte records starting at offset 24 (section 3) with two record types: **type-A** (1,830, associated with a name in the pool) and **type-B** (2,498, no name in the pool);
* a **name string pool** where each name is preceded by constant fields, a **CRC32**, and an extra field (section 4).

---

## 1. Header (24 bytes, big-endian u32)

| Offset | u32 | Description |
|--------|-----|-------------|
| 0x00 | `0x00008008` | `GFC` magic |
| 0x04 | `0x054BD800` | `ASSETS.GOB` size (verified: 88,710,144) |
| 0x08 | `0x000010E7` = **4,327** | Total STBL block count |
| 0x0C | `0x00000726` = **1,830** | Type-A record count (named) |
| 0x10 | `0x00000113` = 275 | Unknown (section metadata) |
| 0x14 | `0x02458800` | GOB offset of the first data block |

> **Important correction:** the values at 0x18-0x2C that an earlier version of this doc described as header "section pairs" are **not header fields**: they are the first two records of the moreter table (offsets 24 and 36), see section 3.

---

## 2. STBL Blocks in ASSETS.GOB

Each asset is stored in an aligned block. A block frame is **5 bytes**:

| Offset | Size | Type | Description |
|--------|------|------|-------------|
| 0x00 | 4 | `char[4]` | Magic: `"STBL"` |
| 0x04 | 1 | `u8` | Format: `0x7A` = zlib-compressed, `0x30` = raw/uncompressed data |
| 0x05 | N | bytes | Payload: zlib stream **or** raw bytes |

Blocks are not fixed-distance; the end of one block is the start of the next `"STBL"` (or end of GOB for the last one). Exact enumeration finds **4,327** STBL blocks, matching header `[2]` - confirming the framing.

Payload extraction:

```python
flag = gob[start+4]
raw  = gob[start+5 : next_STBL_start]
payload = zlib.decompress(raw) if flag == 0x7A else raw
```

The **stored block size** (`size` field in records, section 3) is the *full frame size*: `5 bytes (STBL+flag) + len(zlib/raw) + 4 bytes "ENBL" trailer`. Verified exactly for all 1,827 records with a valid base.

> **64 KB blocks:** there is a subset of blocks (ghost `.gst`, track `.hke`, and loading-screen `.png` files) whose decompressed/raw payload is **exactly 65,536 bytes** (fixed slots). Loading-screen `.png` files are **truncated** inside the slot (640x320, no `IEND` chunk).

---

## 3. Master Record Table

Starting at offset **24**, the GFC is a sequence of **12-byte** records `(field0:u32, field1:u32, field2:u32)`. Scanning in 12-byte steps yields **4,328** records (near the 4,327 block count, edge off-by-one), of two types:

| Type | field0 | field1 | field2 | Count |
|------|--------|--------|--------|-------|
| **A** | `0x00007FFF` | `size` (stored frame size) | `base` in GOB | **1,830** |
| **B** | `id` (sequential: 346, 347, ...) | `size` (pending validation) | `base` in GOB | **2,498** |

* **Type-A** records (`field0 == 0x7FFF` and `base` in the STBL list) are the **1,829/1,830 named assets** in the section 4 pool.
* **Type-B** records (no name in the pool) occupy the remaining offsets. Their `size` field as read is **not reliable** (values like 350/356/362 that do not match the block) - the type-B layout is **pending validation**.
* The two types are **interleaved** in table order; file order is data order in the GOB.

```python
off = 24
while off + 12 <= len(gfc):
    a, b, c = struct.unpack(">III", gfc[off:off+12])
    if a == 0x7FFF and c in bmap:   # type-A
        ...
    off += 12
```

---

## 4. Name Pool

Each asset name lives in the string pool as a NUL-terminated ASCII string. The record preceding it has this layout (verified):

```
... [0xECFD1200] [0xECFD1200] [0x40000000]  <- constant fields
    [crc_field:u32]                         <- CRC32 of the PREVIOUS asset (see section 5)
    [extra_field:u32]                       <- unrelated to size/offset
    [name: ASCII...\0]
```

The constant marker `EC FD 12 00` is reliable (1,830 markers = 1,830 names).

---

## 5. The CRC Is Over the Previous Asset

The `crc_field` stored before name `i` is `CRC32` of the **decompressed payload** of asset `i-1` (zip -1 order). Verification on the payloads of the 1,829 records named by index:

* **1,426 / 1,829 (78%)** match exactly when comparing the previous record's payload CRC with the current record's `crc_field`.
* The ~22% mismatches are consistent with the fact that **not every STBL block in the pool is enumerated by the scanned A+B record subset** (2,318 of 4,327 offsets remain unnamed). The block before the "logical" previous one in the full GOB is not always the immediately previous one in the type-A subset.

This confirms that the CRC is an integrity/identification CRC of the asset content, but the exact record<->block<->name association for the 22% mismatch subset still depends on fully decoding the type-B records.

**CRC32 parameters:** polynomial `0xEDB88320` (standard reflected), `init=0`, `xorout=0` (the "ZIP/ISO-HDLC" value also called `crc32b`).

```python
import zlib, struct
crc = zlib.crc32(payload) & 0xFFFFFFFF
```

---

## 6. Unresolved: 333 "Engine Hashes"

There is a block of **333 `u32` values** in the range `0x36280-0x367C4` of the GFC (just before the final `SST` string) that do **not** appear in the name-pool CRCs. No obvious spatial correlation (position/quantized position) with a fixed offset was found. They are likely:

* CRC/hash values of internal assets whose names are not in the string pool, or
* hashes of a different table (e.g. handler/type names), or
* per-block CRCs not following the "previous asset" scheme.

They are left as the main pending decode item for 100% GFC understanding.

---

## 7. Summary / Usage

```python
# extraction (implemented)
python tools/extract_gfc.py ASSETS.GFC ASSETS.GOB gfc_extracted
```

The extractor:
1. Scans STBL blocks in the GOB and the 12-byte record table.
2. Associates type-A records with name-pool entries.
3. Names recovered assets by hash/positional mapping and falls back to magic-based names for unresolved blocks.
4. Writes `gfc_extracted/_manifest.csv` (used later for paged IGB stitching).

Full understanding of the remaining 333 hashes and type-B records is useful for perfect naming, but **not required** for asset extraction/export.

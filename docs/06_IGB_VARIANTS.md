# IGB Variant Classification (`gfc_extracted/*.igb`)

Total `.igb` files: 483

## Parser Status (after slot-binary support in `igb_lib.IGB`)

- **Parse OK (`igb_lib.IGB`): 454 / 483**.
  - "Clean" v2 (CRC match, sizes 6K-55K): refs/objects/data complete, geometry exportable.
  - **64 KB binary slot** (`len==0x10000`, magic `0xFADA`@40): most chars/karts/tracks/mptracks/trophychars. They parse the same way: IGB v2 with **inflated section counts** (they describe the reserved 64 KB slot, not the real payload) and **paged static-data blocks** (total > 64 KB, so they do not fit in the file).
- **Not IGB (29):** fail with `ValueError('not an IGB file (magic ...)')`. Non-IGB content classified as `.igb` by the extractor's magic fallback: text `0A0D2930`/`3B3B3B3B` (LevelInfo), `0x64726177`="draw" (text), `0x614D7265`="arma", `0x0B000073`, `0x0000000E`, `0xFFFFFFFF` (fill), mislabeled PNG. These are data, not meshes.

## Why the 64 KB Slot Binary Failed Before `igb_lib` (and Why It Works Now)

The "CNK slot binary" variant was **not a different format**: it is IGB v2 wrapped in a 65,536-byte slot:

```
[5 x (size:u32, count:u32)][magic 0xFADA][version 0x80000005]
[types][shader][structs][refs][top][objects][static-data]
[0xFFFFFFFF / trailer / 0x00 padding up to 65536]
```

- `size@0` (= `u32@0`, e.g. coco=0x8C78, crash=0xF4A0) points to a `0xFFFFFFFF` inside the file, but **it is not a section terminator** - it is a real DATA ref `u3=-1` field. It must not be used as a boundary.
- **Section counts are inflated** (they reserve the slot): `refs`/`objects`/`data` can declare thousands of entries but the real payload is smaller. Types (49) and structs (~83-92) are reliable.
- **Static-data blocks** total 1.1-1.2 MB (e.g. arena2 = 664 DATA refs totaling 1,187,741 B) -> **they do not fit in a single 64 KB file**. The slot is a scene window; geometry (`igGeometry`/`igVertexArray`) is described by objects, but the referenced vertex buffers **continue in the STBL frames that follow the slot in the GOB** (64 KB data pages). They are recovered by concatenating the slot tail + those pages.

### Fixes Applied in `igb_lib.IGB`

1. `_read_refs`: stop when an entry no longer looks like a valid ref (`ref_type not in {3,4}`, `ref_size not in {16,28}`, `ref_unk != 0`) instead of trusting the inflated count.
2. `_read_objects`: stop on `struct_id==0xFFFFFFFF` / `size<8`; if a final blob is cut by EOF, keep what fits and stop.
3. `_read_static_data`: stop if `ds` is `0xFFFFFFFF` or exceeds remaining bytes (paged data).
4. `_read_all`: tolerate `struct.error` in `top_object` (EOF in truncated slots).
5. `data_is_complete()` + `reconstruct_data_blocks()`: re-slice DATA-ref blocks from the slot-tail + following GOB pages stream.

`debug_geom.load_igb` now delegates to `igb_lib.IGB` and returns the same tuple `(types, structs, refs, objs, data_blocks, top)` expected by `extract_geometry.py`.

## Geometry Export Results (`extract_geometry.py` over 483 `.igb` files)

| Result | Count |
|--------|-------|
| OBJ with vertexs | **313** (531,307 vertexs / 424,771 faces / 1,455 meshes; e.g. arena2 -> 32 meshes, 25,036v/18,730f, crash -> chassis 6 meshes, coco -> rig) |
| Parse but 0 vertexs | 141 (UI buttons with `prim_ref=INVALID`, levelinfo, anim-cam, fonts) |
| Geometry walk error | **0** (paged data is reconstructed) |
| Not IGB (29) | the non-IGB files listed above |

Note: before page reconstruction there were **157** OBJs (50,523v / 40,307f) with ~156 walk errors. Page reconstruction adds **156** new files (all slots).

## Paged Static Data Is Recoverable

The "paged" data of slots is **not lost**: it lives in the STBL frames that follow the slot inside `ASSETS.GOB`. The GOB is a **fixed 64 KB slot** binary (2,313 of its 4,327 frames are exactly 65,536 bytes). Each IGB slot is followed by a run of data pages:

```
[IGB slot arena2.igb @ 0x3586800]  -> scene graph + first ~10KB of data
[page 1 @ 0x358a800] 65536 B       -> data stream continuation
[page 2 @ 0x3591800] 65536 B       -> ...
[ ... until sections[3].size = 1,105,148 B is covered ... ]
[IGB slot arena3.igb]              -> next asset
```

The slot stores the **prefix** of the virtual data area in its tail; the following pages continue the **same byte stream**. `IGB.reconstruct_data_blocks(next_payloads)` concatenates slot tail + pages until `sections[3]['size']` is reached and re-slices blocks according to DATA refs (400/400 for arena2, 1,105,148 bytes exact).

Implementation:
- `tools/igb_lib.py`: `data_is_complete()` and `reconstruct_data_blocks()`.
- `tools/extract_gfc.py`: `GobFrameIndex` (lazy STBL frame index, decompressed payloads).
- `tools/extract_geometry.py` and `tools/export_all.py`: `--gob ASSETS.GOB --manifest ...`

GFC note: the ~2,494 type-B records (not named in the pool) appear to describe precisely these continuation data pages; they are not needed for stitching because the page run length is already fixed by `sections[3]['size']`.

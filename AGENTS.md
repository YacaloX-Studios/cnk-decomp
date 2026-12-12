# AGENTS

Working environment notes for this repo (Crash Nitro Kart reverse-engineering).

## Tooling

- Python 3.14 (`py -3` / `python`). PowerShell 5.1 shell on win32. Working dir is the repo root.
- Temp scratch scripts live in `C:\Users\Admin\AppData\Local\Temp\opencodec\` (pre-approved external dir).

## Commands

### Extract the GFC asset archive

```powershell
python tools/extract_gfc.py [ASSETS.GFC] [ASSETS.GOB] [out_dir]
# default out_dir: gfc_extracted
```

Recovers all **4,327** STBL frames. Naming tiers:
1. CRC32(content) correlation vs the GFC pool -> ~1,430 assets.
2. Positional shift `recA[i] <-> pool[i+1].name` (validated against content magic) -> ~352 assets.
3. Content-magic fallback `block_NNNNN.<ext>` -> remaining blocks.

### Run the asset-export pipeline (after GFC extraction)

```powershell
python tools/export_all.py        # runs extract_gfc.py + igbs + geometry export
```

### Geometry / IGB extraction

```powershell
python tools/extract_geometry.py [ASSET.igb] [OUT.obj]
# e.g. python tools/extract_geometry.py gfc_extracted/ps2/gfx/items/crystal.igb crystal.obj
# For 64KB slot files with paged static data, pass the GOB + manifest:
python tools/extract_geometry.py gfc_extracted/ps2/gfx/mptracks/arena2.igb arena2.obj `
    --gob ASSETS.GOB --manifest gfc_extracted/_manifest.csv
```

### IGB parser status (`igb_lib.IGB`)

- **454/483 `.igb` files parse** (94%). 29 are non-IGB content mislabeled `.igb` (LevelInfo text, PNG, `0xFFFFFFFF` fill) - these raise `ValueError` and are data, not meshes.
- The CNK **64KB slot-binary variant** (chars/karts/tracks/mptracks/extanim/UI) is not a different format: it is v2 IGB with **paged static-data**. The 64KB slot holds only the scene graph + the first ~10KB of the data section; the remaining bytes are **the STBL frames that immediately follow the slot in ASSETS.GOB** (each a 64KB "data page"). The page run length is fixed by `sections[3]['size']` (e.g. arena2 = 1,105,148 B = slot tail + 17 following frames, exactly). `igb_lib.IGB.reconstruct_data_blocks()` re-slices the DATA-ref blocks from the stitched stream.
- Geometry export (`extract_geometry.py` / `export_all.py --gob ... --manifest ...`): **313 of 454** produce OBJ (**531,307 verts / 424,771 faces / 1,455 meshes**). The remaining 141 parsed files are data/UI/anim (0 verts by design). No walk errors.
- `export_all.py` walks `gfc_extracted` and stitches pages when `--gob` + `--manifest` are provided.
- `debug_geom.load_igb` delegates to `igb_lib.IGB` and returns the same tuple `(types, structs, refs, objs, data_blocks, top)`.

### Diagnostics / scratch

Diagnostic scripts (`diagNN.py`) are single-use; re-run from the temp folder:

```powershell
python C:\Users\Admin\AppData\Local\Temp\opencodec\diagNN.py
```

### Executable analysis / decomp (SLUS_206.49)

```powershell
python tools/analyze_elf.py SLUS_206.49      # byte-exact ELF header/segments, both endiannesses
python tools/decomp_split.py SLUS_206.49.c src/decomp   # 440 real / 13,999 stub functions
```

- `src/decomp/inventory.csv` = full function census (`kind=real|stub`).
- `src/decomp/real/` = one clean `.c` per recovered function; 67 named via the `SYMBOLS` table in `decomp_split.py`, plus auto-classified pure-copy leaves (`core/struct`).
- **Caveat**: only **214 of the 440 "real"** bodies actually contain logic; the other 226 reduce to `halt_baddata()` / `halt_unimplemented()` (unrecovered). See `docs/09_ROADMAP.md`.
- **Stub classification** (`tools/classify_stubs.py`): the **13,999 "stubs" are genuine R5900 code**, not garbage. Every one starts with the MIPS `addiu sp` prologue (`0x27bdxxxx`). Binary census over the on-disc ELF: **13,916 `code`** + **83 `thunk`** + 0 other categories. Writes `stub_classify.csv` + `stub_census.md` to `src/decomp/analysis/`.
- **Symbol registry** (`tools/make_registry.py`): merges symbol + status + size + confidence + callers/callees + score into `src/decomp/analysis/symbols.csv` (14,439 rows). Status classes: `real_c` (67 named), `real_logic` (147), `pseudo_stub` (226), `stub_code` (13,916), `stub_thunk` (83).
- **Signature inference** (`tools/infer_types.py`): decodes the on-disc LE ELF at every function and gathers evidence (args, ptr-vs-int taint, return kind, struct field offsets/pointer-chases, absolute `jal` targets, constants, float/COP2/SIMD flags). Writes `inferred_types.csv`, `binary_call_edges.csv` (**45,203 edges**), `inferred_types.md`, and `inferred_structs.json`.
- **Type propagation** (`tools/propagate_types.py`): pushes evidence across the binary call graph to a fixed point. Provenance levels: `DIRECT` > `STRUCT_FIELD` > `CALL_PROPAGATED` > `RETURN_PROPAGATED` > `HEURISTIC`; confidence decays 0.85/hop. Emits `propagated_types.csv`, `type_conflicts.csv`, `type_chains.json`, and `hub_metrics.csv`.
- **Header promotion** (`tools/emit_structs.py`): emits compilable `include/engine/types.h`, `include/engine/substruct_seeds.h`, and `include/engine/signatures.h`. Names remain layout-derived.
- **Architecture clusters** (`tools/arch_clusters.py`): reads `hub_metrics.csv` + `hub_names.csv` + edges, BFS-es hubs upstream/downstream, emits `arch_map.csv` and `arch_clusters.md`.
- **Conflict report** (`tools/conflict_report.py`): ranks real-logic conflicts by severity (`conflict_report.md`).
- **Substruct composition** (`tools/compose_structs.py`): promotes high-overlap seed pairs into nested sub-struct candidates (`composed_structs.md/.json`).
- **Recovery packs** (`tools/recovery_sheets.py`, `tools/recovery_asm.py`, `tools/recovery_ledger.py`): per-function evidence sheets, flat R5900 asm, and a worklist/ledger.

### Byte-exact matching

```powershell
python tools/match_baseline.py SLUS_206.49   # freeze baseline
python tools/match_check.py --self            # sanity: 100% by construction
python tools/recompile_match.py -O2           # recompile recovered C
python tools/decomp_progress.py --candidate src/decomp/analysis/recompiled/candidate `
    --out build/SLUS_206.49/report.json
```

- Baseline: `src/decomp/analysis/match_baseline.csv` (14,439 functions / 5,287,196 bytes, per-function sha256).
- Current status: **6 recovered C files / 7 candidate bins, 0 / 14,439 byte-exact matches** (report 0.00%).
- The retail ELF is genuine little-endian (`data=1`, R5900). Compare candidate bytes directly to baseline bytes (no byte swap).

### CI / decomp.dev

- `build.yml` (main): version matrix (`SLUS_206.49`), runs the ee-gcc 2.96 sweep (`-O2/-O1/-O0`), merges best candidates, generates `build/SLUS_206.49/report.json`, uploads `SLUS_206.49_report`, and optionally POSTs to decomp.dev when `DECOMP_DEV_TOKEN` is configured.
- `decomp-ci.yml`: focused syntax/analysis/header gate.
- The decomp.dev token must come from `secrets.DECOMP_DEV_TOKEN`; never commit local decomp.dev server state (`config.yml`, `db.sqlite`, `jobs.sqlite`).

### SN Systems ProDG ee-gcc 2.95.3 (local, Win32)

Verified local toolchain (verified): `F:\Descargas\ee-gcc2.95.3-136\usr\local\sce\ee\gcc\bin\ee-gcc.exe`.

- Real 32-bit Windows PE (i686) cross-compiler; runs natively on this machine, no WSL/cygwin.
- `-v` reports `gcc version 2.95.3 20010315 (release) / SN SYSTEMS ProDG rel 2.0b` / `EE 2.9-ee-000225-1`, target `ee`.
- `-dM -E -x c /dev/null` reports `__MIPSEL__=1`, `__R5900=1`, `__R5900__=1` (little-endian R5900 confirmed), no `__mips_hard_float` macro defined.
- Use with `-B F:/Descargas/ee-gcc2.95.3-136/usr/local/sce/ee/lib/gcc-lib/ee/2.95.3/` so cc1/cpp0 are found. `-I tools/sn_include` supplies a minimal `stdint.h` shim (the SDK libc headers are not present in this archive).
- `tools/recompile_match.py` auto-detects this path (and `CNK_SN_GCC` / `tools/toolchains/sn-prodg-ee-2.95.3/...`) as the `sn-ee-gcc` tier. It compiles with `-G0 -O<n>`; no `-ffunction-sections` (GCC 2.95.3 does not support it), so the whole `.c` is compiled and functions are sliced from the object symbol table.
- Best effort: the retail binary reports `Append: GCC2096 SCE2700` (a 2.96/SCE build), so this 2.95.3 SN build is an era-correct LE MIPS approximation, not the exact original compiler. Expect size/register/stack-layout drift and few or zero byte-exact matches.

### Retail-compiler fetch (blocked by environment)

`curl`/`wget` are not installed in the WSL2 distro, and unauthenticated `gh release download` from WSL2 was blocked by a GitHub API rate limit in this environment. The canonical compiler archives (decomp.me compilers) to fetch from a networked shell:

```bash
# SCE ee-gcc 2.96 ("GCC2096", the Append: string the binary reports) - Linux i386
wget https://github.com/decompme/compilers/releases/download/compilers/ee-gcc2.96.tar.xz
# SN ProDG ee-gcc 2.95.3-136 (Win32, also usable for comparison)
wget https://github.com/decompme/compilers/releases/download/compilers/ee-gcc2.95.3-136.tar.xz
# GNU ee-gcc 2.9-991111-01 (PS2 Linux/devkit variant)
wget https://github.com/decompme/compilers/releases/download/compilers/ee-gcc2.9-991111-01.tar.xz
# host compiler + as (needed to drive/link some 2.96 builds)
wget https://github.com/decompme/compilers/releases/download/compilers/i386-gcc-2.7.2.2.tar.xz
```

## Hard Rules

- Address rule: `FUN_xxxxxxxx` in the decomp corresponds to ELF vaddr `0x00100000 + 0xxxxxxxx` (file offset == vaddr for the single LOAD segment).
- The ELF is **little-endian**. Do not swap bytes when comparing candidate instruction bytes to the baseline.
- Do not silently change `include/engine/types.h` field offsets without binary evidence; the header is pinned by `_Static_assert`s in `validate_headers.c`.
- Prefer evidence-backed naming (symbols, strings, call graph, struct access patterns). Keep uncertain names/layout-derived.
- Never commit game assets, copyrighted binaries beyond the original ELF already tracked by project policy, or local secrets (`DECOMP_DEV_TOKEN`, decomp.dev local DB/config).

## Known Pitfalls

- IGB `struct_def.fields` is indexed by slot (`field.index`), not by position in the list. Always use `get_field(obj, slot)`.
- Geometry vertex/index data in 64KB slot assets lives in following GOB frames; parsing the slot alone gives scene graph but incomplete data.
- `decomp_split.py` must be rerun after changing `SYMBOLS`; stale split files can leave orphan names.
- The 13,999 "stubs" are real code/thunks in the binary; "stub" in this repo means "not recovered into a clean C body yet", not "garbage".

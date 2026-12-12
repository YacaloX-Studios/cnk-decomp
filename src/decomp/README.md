# src/decomp - Readable SLUS_206.49 Decomposition

Generated from the raw Ghidra-style export `SLUS_206.49.c` (162,665 lines, 14,439 functions) by `tools/decomp_split.py`.

Address rule: `FUN_xxxxxxxx` == ELF vaddr `0x00100000 + 0xXXXXXXXX`.

## Layout

```
src/decomp/
+-- real/                     one clean .c file per recovered function (440)
|   +-- packed_bits_write.c   FUN_0010e780  core/bitstream
|   +-- packed_bits_read.c    FUN_0010ee50  core/bitstream
|   +-- gaussjordan_solve.c   FUN_003a0730  math/matrix
|   `-- ...                   (see inventory.csv)
+-- recovered/                hand-recovered C for the matching loop
+-- analysis/                 generated evidence and matching artifacts
+-- inventory.csv             address, raw FUN_ name, assigned symbol, module,
|                             body bytes, kind (real|stub) - 14,439 rows
`-- stub_addresses.txt        the 13,999 halt_baddata() addresses, one hex per line
```

## Status

- **440 real, documented bodies** - functions for which the decompiler produced code.
- **13,999 stubs** - bodies containing only `halt_baddata();` (bad-instruction/data). They carry no recovered code.
- **67 positively identified** (named in `SYMBOLS` in `decomp_split.py`) plus 17 auto-classified pure-copy leaves. Every file keeps its raw `FUN_` name in the header so it always cross-references the original address.

Important caveat: only **214 of the 440 "real"** bodies contain actual logic; the other 226 reduce to `halt_baddata()` / `halt_unimplemented()` (unrecovered pseudo-stubs). See `docs/09_ROADMAP.md`.

## Add a Symbol

Edit the `SYMBOLS` table in `tools/decomp_split.py` (`addr -> name/module/note`), then rerun:

```powershell
python tools/decomp_split.py SLUS_206.49.c src/decomp
```

New symbol names are reflected in `real/*.c` filenames and `inventory.csv`.

## Useful Analysis Outputs

- `analysis/symbols.csv` - moreter registry.
- `analysis/features.csv`, `analysis/call_edges.csv`, `analysis/roadmap.md` - decomp priority data.
- `analysis/inferred_types.*`, `analysis/propagated_types.csv` - type evidence.
- `analysis/recovery_worklist.csv`, `analysis/recovery_sheets/` - per-function recovery packs.
- `analysis/match_baseline.csv` - frozen byte-exact baseline for matching.

[![Build Status]][actions] [![Listed on decmp](https://decmp.dev/listed.svg)](https://decmp.dev/YacaloX-Studios/cnk-decomp) [![linked](https://api.decmp.dev/badge/YacaloX-Studios/cnk-decomp.svg?measure=complete_code_percent&label=linked)](https://decmp.dev/YacaloX-Studios/cnk-decomp)

[Build Status]: https://github.com/YacaloX-Studios/cnk-decomp/actions/workflows/build.yml/badge.svg
[actions]: https://github.com/YacaloX-Studios/cnk-decomp/actions/workflows/build.yml

# Crash Nitro Kart Decomp

Reverse-engineering project for **Crash Nitro Kart** (PS2 / Xbox / GameCube, 2003, developed by Vicarious Visions, published by Universal Interactive / Vivendi Universal Games).

This repository contains the analysis tools and format documentation produced by our own reverse engineering of the game's proprietary containers:

- **GFC / GOB** - asset archive and its index (4,327 STBL frames, 64 KB slot layout)
- **IGB v5** - "Intrinsic Geometry Binary" (Vicarious Visions' Velocity engine): meshes, animations, textures
- **OBJ / MTL** - geometry export

## Disclaimer

This project does not contain copyrighted assets.

Users must provide their own legally obtained copy of Crash Nitro Kart.

The game and all of its assets are (c) 2003 Universal Interactive / Vivendi Universal Games; the Crash Bandicoot IP is owned by Activision Blizzard (Microsoft). Nothing in this repository grants permission to redistribute the game's data.

## Current Status

### Assets
- [x] GFC/GOB extraction
- [x] 4,327 STBL frames recovered
- [x] IGB v5 parsing
- [x] Geometry export (313/454 files, 531k verts)
- [x] Texture extraction
- [x] Animation extraction
- [x] Audio extraction (VAGP -> WAV)

### Executable
- [x] ELF analysis (genuine little-endian MIPS ELF; both-endian decoder retained)
- [x] Function inventory (14,439 functions: 440 recovered "real" + 13,999 stubs)
- [x] Stub classification (13,916 code + 83 thunk = real R5900, not garbage)
- [x] Subsystem census + symbol registry (`src/decomp/analysis/symbols.csv`)
- [x] Type inference, propagation, hub/cluster and conflict analysis (Phases 3A-3H, `docs/10_TYPES.md`)
- [x] Typed prototypes for all 214 logic functions (`include/engine/logic_signatures.h`)
- [x] Build-environment check (`tools/build_check.py`, `make check`, `docs/11_BUILD.md`)
- [x] Matching harness: frozen baseline + per-function parity + recompile loop (Phase 4E/4F)
- [ ] Recover remaining functions (214 with real logic; 6 hand-recovered C files / 7 candidate bins so far)
- [ ] Byte-exact matching (0 / 14,439 functions EXACT; decomp.dev badge currently 0.00%)

## Repository Layout

```
+-- docs/                format specs, research notes, CI/progress guide
+-- tools/               extraction, parsing, export, analysis and matching scripts
+-- src/decomp/
|   +-- real/            440 clean per-function bodies from the raw split
|   +-- recovered/       hand-recovered C bodies for the matching loop
|   `-- analysis/        generated evidence (registry, types, hubs, worklist,
|                        match baseline, candidate bins, reports)
+-- include/engine/      promoted C headers (types.h, signatures.h, ...)
+-- build/<version>/report.json   generated decomp.dev report (gitignored)
+-- .github/workflows/   build.yml (versioned report) + decomp-ci.yml (gates)
+-- README.md
`-- .gitignore
```

## Progress Tracking (decomp.dev)

This project reports matching progress to [decomp.dev](https://decomp.dev/YacaloX-Studios/cnk-decomp) (badge above). The CI workflow [build.yml](.github/workflows/build.yml) uses a **version matrix** (`SLUS_206.49`) and generates/uploads `build/SLUS_206.49/report.json` as the `SLUS_206.49_report` artifact on every push/PR. Full details are in [docs/12_CI_PROGRESS.md](docs/12_CI_PROGRESS.md).

### 1. Configure target objects

The system needs to compare rewritten code against the original binaries:

- Make sure you have the object files (`.o`) that represent the "complete" state of the binary. In this repo the frozen baseline is [`src/decomp/analysis/match_baseline.csv`](src/decomp/analysis/match_baseline.csv) (14,439 functions / 5,287,196 bytes, per-function sha256), and candidates are written as `src/decomp/analysis/recompiled/candidate/<addr>.bin` via [`tools/recompile_match.py`](tools/recompile_match.py).
- If you migrate to **splat** to disassemble `SLUS_206.49`, enable the option that emits full objects instead of one `.s` per function:

  ```bash
  # in splat config yaml or CLI:
  --make-full-disasm-for-code
  ```

  This makes splat emit comparable full objects (`.o`) so objdiff can measure progress per compilation unit.

### 2. Generate the report with objdiff

The standard way to send data to the platform is through **objdiff** (or this repo's own generator):

```bash
# Option A - built-in generator (no native dependencies, already integrated in CI):
python tools/decomp_progress.py --out build/SLUS_206.49/report.json
cat build/SLUS_206.49/report.json  # { measures: { matched_code_percent: ... }, categories: [...] }

# Option B - if you use objdiff-cli (the workflow prefers it when available):
#   objdiff-cli report generate -o build/SLUS_206.49/report.json
#   python tools/decomp_progress.py --out build/SLUS_206.49/report.json  # fallback

# objdiff config (regenerable; "main" unit until splat is wired up):
python tools/generate_objdiff_config.py --check
python tools/generate_objdiff_config.py        # writes objdiff.json
```

The [`build.yml`](.github/workflows/build.yml) workflow does exactly this and uploads the `SLUS_206.49_report` artifact with `actions/upload-artifact@v4`. You can reproduce it locally:

```powershell
python tools/decomp_progress.py --candidate src/decomp/analysis/recompiled/candidate `
    --out build/SLUS_206.49/report.json
```

Without a candidate, the report is 0.00% over 14,439 functions / 5,287,196 bytes frozen in `match_baseline.csv` - a valid report for publishing the initial badge. A candidate function counts as a match only when both its size **and** sha256 match the baseline.

### 3. Install the GitHub App

To have your project listed and updated automatically:

1. Go to [decomp.dev](https://decomp.dev) and create the project under `Manage -> New` (suggested slug: `YacaloX-Studios/cnk-decomp`).
2. Install its **GitHub App** on your repository or organization (Settings -> GitHub Apps -> `decomp.dev` -> Install).
3. In `Settings -> Secrets and variables -> Actions`, add the `DECOMP_DEV_TOKEN` secret (a token with `report:write` scope generated on decomp.dev).
4. The `build.yml` workflow contains the final `publish to decomp.dev` step, which automatically POSTs `https://decomp.dev/api/YacaloX-Studios/cnk-decomp/report`; the bot will comment progress deltas on your Pull Requests.

Without the token, CI stays green (the step is `if: env.DECOMP_DEV_TOKEN != ''`), so forks do not fail.

> Security: the token is **never** committed. `.gitignore` excludes `config.yml`, `.github/workflows/config.yml`, and `db.sqlite`/`jobs.sqlite` (local decomp.dev server state); the workflow only reads `secrets.DECOMP_DEV_TOKEN`. A PAT leaked in a previous commit must be revoked on GitHub, not just deleted.

### 4. Query and validate the API

If you use custom tools outside objdiff, you can structure reports using its Protocol Buffers (protobuf) schema and send them directly through its API. Explore the endpoints in the [decomp.dev API explorer](https://decomp.dev/api) to customize progress badges as well - e.g. `https://decomp.dev/YacaloX-Studios/cnk-decomp.svgamode=shield&measure=matched_code_percent`.

## Usage

Requires a legally obtained copy of the game in the repo root. From the repo root:

```powershell
# 1. Extract the GFC asset archive (all 4,327 STBL frames -> gfc_extracted/)
python tools/extract_gfc.py ASSETS.GFC ASSETS.GOB gfc_extracted

# 2. Export OBJ geometry from a single IGB file
python tools/extract_geometry.py gfc_extracted/ps2/gfx/items/crystal.igb crystal.obj

#    64KB slot files (chars/karts/tracks) page their static data across the
#    frames that follow them in ASSETS.GOB. Pass --gob/--manifest to stitch:
python tools/extract_geometry.py gfc_extracted/ps2/gfx/mptracks/arena2.igb arena2.obj `
    --gob ASSETS.GOB --manifest gfc_extracted/_manifest.csv

# 3. Batch-export all geometry (+ textures, + animations)
python tools/export_all.py --gob ASSETS.GOB --manifest gfc_extracted/_manifest.csv
```

## Documentation

- `docs/01_FORMATS.md` - GFC / GOB / IGB format overview
- `docs/02_PHYSICS.md` - kart physics CSV parameters
- `docs/03_ELF_ANALYSIS.md` - SLUS_206.49 ELF analysis notes
- `docs/04_EXTRACTION.md` - end-to-end extraction pipeline
- `docs/05_GFC_SPEC.md` - GFC (Game File Catalog) byte-exact spec
- `docs/06_IGB_VARIANTS.md` - IGB v5 parser status and the 64 KB slot / paged static-data recovery
- `docs/07_EXECUTABLES.md` - SLUS_206.49 / IOPRP255.IMG / SYSTEM.CNF, ELF segments, and function inventory
- `docs/08_SUBSYSTEMS.md` - subsystem census of the 440 real functions
- `docs/09_ROADMAP.md` - quantitative decomp priority: call graph, VU0 kernels, leaf auto-classification
- `docs/10_TYPES.md` - signature evidence, anonymous structs, conflict triage, hub dissection and architecture clusters
- `docs/11_BUILD.md` - build-environment check, EE toolchain tiers and the byte-exact recompile/match loop
- `docs/12_CI_PROGRESS.md` - objdiff config, versioned decomp.dev report and CI workflow
- `src/decomp/README.md` - layout of the recovered C decomposition
- `AGENTS.md` - working environment notes for contributors/agents

## Executable Decompilation

```powershell
# 1. Analyze the ELF (both endiannesses, byte-exact)
python tools/analyze_elf.py SLUS_206.49

# 2. Split the raw export into a readable decomposition
python tools/decomp_split.py SLUS_206.49.c src/decomp

# 3. Classify the 13,999 "stub" functions by their ELF opcodes
python tools/classify_stubs.py SLUS_206.49 src/decomp

# 4. Score features / call graph / leaf ranking
python tools/score_functions.py

# 5. Build the moreter symbol registry
python tools/make_registry.py

# 6. Infer function signatures + anonymous structs from the binary
python tools/infer_types.py SLUS_206.49 src/decomp

# 7. Propagate types, promote headers, compose substructs, color hub clusters
python tools/propagate_types.py
python tools/emit_structs.py
python tools/compose_structs.py
python tools/arch_clusters.py

# 8. Per-function recovery packs: evidence sheets + flat R5900 asm + ledger
python tools/recovery_sheets.py
python tools/recovery_asm.py
python tools/recovery_ledger.py

# 9. Byte-exact loop: freeze baseline, recompile recovered C, check parity
python tools/match_baseline.py SLUS_206.49
python tools/match_check.py --self          # sanity: 100% by construction
make match                                  # recompile_match.py + match_check

# 10. Publishable progress report (decomp.dev schema)
python tools/generate_objdiff_config.py
python tools/decomp_progress.py --out build/SLUS_206.49/report.json
```

Outputs:

- `src/decomp/inventory.csv` - full function census (`kind=real|stub`, module, body size)
- `src/decomp/real/` - 440 clean per-function C files (67 named + 17 auto-classified pure-copy leaves)
- `src/decomp/analysis/stub_classify.csv` - per-stub binary verdict (`code`/`thunk`)
- `src/decomp/analysis/symbols.csv` - moreter registry (address/size/subsystem/confidence/callers/callees/status)
- `src/decomp/analysis/` - features, call graph, inferred types/structs, propagated types, conflicts, hub/arch reports, recovery worklist/sheets/asm
- `include/engine/` - promoted C headers (`types.h`, `signatures.h`, `logic_signatures.h`, `substruct_seeds.h`, `validate_headers.c`)

Status at latest: **440 real / 13,999 stubs (13,916 code + 83 thunks)**, with **214/440 real bodies containing actual logic**. The remaining 226 "real" bodies are pseudo-stubs (`halt_baddata`/`halt_unimplemented`) that still need recovery from raw bytes/Ghidra. 6 hand-recovered C files (7 candidate bins) are in the matching loop; byte-exact matches remain 0/14,439.

## What This Repo Is (and Is Not)

This is a **clean-room analysis + asset extraction** project:

- Yes: format specifications, parsers, exporters, and decompilation analysis derived from observing the binary and its outputs.
- No: no game assets, no copyrighted data, no decompiled game code redistributed as a playable build.

If you contribute, keep it clean-room: document observations and reproduce behavior from scratch.

[![Build Status]][actions] [![Listed on decmp](https://decmp.dev/listed.svg)](https://decmp.dev/YacaloX-Studios/cnk-decomp)[![linked](https://api.decmp.dev/badge/YacaloX-Studios/cnk-decomp.svg?measure=complete_code_percent&label=linked)](https://decmp.dev/YacaloX-Studios/cnk-decomp)
=============

[Build Status]: https://github.com/YacaloX-Studios/cnk-decomp/actions/workflows/build.yml/badge.svg
[actions]: https://github.com/YacaloX-Studios/cnk-decomp/actions/workflows/build.yml

# Crash Nitro Kart Decomp

Reverse-engineering project for **Crash Nitro Kart** (PS2 / Xbox / GameCube, 2003,
developed by Vicarious Visions, published by Universal Interactive / Vivendi Universal Games).

This repository contains the analysis tools and format documentation produced by our own
reverse engineering of the game's proprietary containers:

- **GFC / GOB** — asset archive and its index (4327 STBL frames, 64KB-slot layout)
- **IGB v5** — "Intrinsic Geometry Binary" (Vicarious Visions' Velocity engine): meshes,
  animations, textures
- **OBJ / MTL** geometry export

## Disclaimer

This project does not contain copyrighted assets.

Users must provide their own legally obtained copy of Crash Nitro Kart.

The game and all of its assets are © 2003 Universal Interactive / Vivendi Universal Games;
the Crash Bandicoot IP is owned by Activision Blizzard (Microsoft). Nothing in this
repository grants permission to redistribute the game's data.

## Current Status

### Assets
- [x] GFC/GOB extraction
- [x] 4327 STBL frames recovered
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
- [x] Type inference, propagation, hub/cluster and conflict analysis (Phases 3A–3H, `docs/10_TYPES.md`)
- [x] Typed prototypes for all 214 logic functions (`include/engine/logic_signatures.h`)
- [x] Build-environment check (`tools/build_check.py`, `make check`, `docs/11_BUILD.md`)
- [x] Matching harness: frozen baseline + per-function parity + recompile loop (Phase 4E/4F)
- [ ] Recover remaining functions (214 with real logic; 6 hand-recovered C files / 7 candidate bins so far)
- [ ] Byte-exact matching (0 / 14,439 functions EXACT; decomp.dev badge currently 0.00%)

## Repository layout

```
├── docs/                format specs, research notes, CI/progress guide
├── tools/               extraction, parsing, export, analysis and matching scripts
├── src/decomp/
│   ├── real/            440 clean per-function bodies from the raw split
│   ├── recovered/       hand-recovered C bodies for the matching loop
│   └── analysis/        generated evidence (registry, types, hubs, worklist,
│                        match baseline, candidate bins, reports)
├── include/engine/      promoted C headers (types.h, signatures.h, ...)
├── build/<version>/report.json   generated decomp.dev report (gitignored)
├── .github/workflows/   build.yml (versioned report) + decomp-ci.yml (gates)
├── README.md
└── .gitignore
```

## Progress tracking (decomp.dev)

This project reports matching progress to [decomp.dev](https://decomp.dev/YacaloX-Studios/cnk-decomp) (badge above). The CI workflow [build.yml](.github/workflows/build.yml) uses a **version matrix** (`SLUS_206.49`) and generates/uploads `build/SLUS_206.49/report.json` as the `SLUS_206.49_report` artifact on every push/PR. Full details in [docs/12_CI_PROGRESS.md](docs/12_CI_PROGRESS.md).

### 1. Configurar los archivos objetivo (target objects)

El sistema necesita comparar tu código reescrito contra los binarios originales:

- Asegúrate de tener los objetos (`.o`) que representen el estado "completado" del binario. En este repo el baseline congelado es [`src/decomp/analysis/match_baseline.csv`](src/decomp/analysis/match_baseline.csv) (14.439 funciones / 5.287.196 bytes, sha256 por función) y los candidatos se vuelcan como `src/decomp/analysis/recompiled/candidate/<addr>.bin` vía [`tools/recompile_match.py`](tools/recompile_match.py).
- Si migras a **splat** para desensamblar `SLUS_206.49`, activa el parámetro que fuerza objetos completos en lugar de un `.s` por función:

  ```bash
  # en splat config yaml o CLI:
  --make-full-disasm-for-code
  ```

  Esto hace que splat emita objetos completos (`.o` comparables) y objdiff pueda medir el progreso por unidad de compilación.

### 2. Generar el reporte con objdiff

La forma estándar de enviar datos a la plataforma es mediante **objdiff** (o el generador propio de este repo):

```bash
# Opción A — generador propio (sin dependencias nativas, ya integrado al CI):
python tools/decomp_progress.py --out build/SLUS_206.49/report.json
cat build/SLUS_206.49/report.json  # { measures: { matched_code_percent: ... }, categories: [...] }

# Opción B — si usas objdiff-cli (el workflow la prefiere cuando está disponible):
#   objdiff-cli report generate -o build/SLUS_206.49/report.json
#   python tools/decomp_progress.py --out build/SLUS_206.49/report.json  # fallback

# Config de objdiff (regenerable; unidad "main" hasta cablear splat):
python tools/generate_objdiff_config.py --check
python tools/generate_objdiff_config.py        # escribe objdiff.json
```

El workflow [`build.yml`](.github/workflows/build.yml) hace exactamente esto y sube el artefacto `SLUS_206.49_report` con `actions/upload-artifact@v4`. Puedes replicarlo local:

```powershell
python tools/decomp_progress.py --candidate src/decomp/analysis/recompiled/candidate `
    --out build/SLUS_206.49/report.json
```

Sin candidato el reporte es 0.00% sobre 14,439 funciones / 5,287,196 bytes congelados en
`match_baseline.csv` — un reporte válido para publicar el badge inicial. Cada función
candidata cuenta como match solo si su tamaño **y** su sha256 coinciden con el baseline.

### 3. Instalar la aplicación de GitHub

Para que tu proyecto aparezca listado y se actualice solo:

1. Dirígete a [decomp.dev](https://decomp.dev) y crea el proyecto en `Manage → New` (slug sugerido: `YacaloX-Studios/cnk-decomp`).
2. Instala su **GitHub App** en tu repositorio u organización (Settings → GitHub Apps → `decomp.dev` → Install).
3. En `Settings → Secrets and variables → Actions` añade el secreto `DECOMP_DEV_TOKEN` (token con scope `report:write` generado en decomp.dev).
4. El workflow `build.yml` contiene el paso final `publish to decomp.dev` que hace `POST https://decomp.dev/api/YacaloX-Studios/cnk-decomp/report` automáticamente; el bot comentará en tus Pull Requests el delta de progreso.

Sin el token el CI sigue verde (el paso es `if: env.DECOMP_DEV_TOKEN != ''`), así que los forks no fallan.

> Seguridad: el token **nunca** se versiona. `.gitignore` excluye `config.yml`,
> `.github/workflows/config.yml` y `db.sqlite`/`jobs.sqlite` (estado del servidor
> local de decomp.dev); el workflow solo lee `secrets.DECOMP_DEV_TOKEN`. Un PAT
> filtrado en un commit anterior debe revocarse en GitHub, no solo borrarse.

### 4. Consultar y validar la API

Si usas herramientas personalizadas ajenas a objdiff, puedes estructurar tus reportes usando su esquema de Protocol Buffers (protobuf) y enviarlos directamente mediante su API. Explora los endpoints en el [API explorer de decomp.dev](https://decomp.dev/api) para personalizar también tus medallas (badges) de progreso — p. ej. `https://decomp.dev/YacaloX-Studios/cnk-decomp.svg?mode=shield&measure=matched_code_percent`.

## Usage

Requires a legally obtained copy of the game in the repo root. From the repo root:

```powershell
# 1. Extract the GFC asset archive (all 4327 STBL frames -> gfc_extracted/)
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

- `docs/01_FORMATS.md` — GFC / GOB / IGB format overview
- `docs/05_GFC_SPEC.md` — GFC (Gob File Container) byte-exact spec
- `docs/06_IGB_VARIANTS.md` — IGB v5 parser status and the 64KB slot / paged
  static-data recovery
- `docs/04_EXTRACTION.md` — end-to-end extraction pipeline (audio included)
- `docs/07_EXECUTABLES.md` — SLUS_206.49 / IOPRP255.IMG / SYSTEM.CNF, ELF
  segments, and the function inventory (440 recovered / 13,999 stubs)
- `docs/08_SUBSYSTEMS.md` — subsystem census of the 440 real functions
  (shape distribution, module map, key recovered areas, leaf heuristics)
- `docs/09_ROADMAP.md` — quantitative decomp priority: call graph, VU0 kernels,
  leaf auto-classification, what to decompile first
- `src/decomp/analysis/stub_census.md` — binary stub classification of the
  13,999 "stubs" (13,916 real code / 83 thunks; confirmed via ELF opcodes,
  not garbage)
- `src/decomp/analysis/symbols.csv` — master symbol registry
  (address / size / subsystem / confidence / callers / callees / status)
- `docs/10_TYPES.md` — Phase 3: signature evidence, anonymous structs, conflict
  triage, hub dissection and architecture clusters
- `docs/11_BUILD.md` — build-environment check, EE toolchain tiers and the
  byte-exact recompile/match loop
- `docs/12_CI_PROGRESS.md` — objdiff config, versioned decomp.dev report and CI
  workflow (`build.yml` / `decomp-ci.yml`)

## Executable decompilation

```powershell
# 1. Analyze the ELF (both endiannesses, byte-exact)
python tools/analyze_elf.py SLUS_206.49

# 2. Split the raw export into a readable decomposition
python tools/decomp_split.py SLUS_206.49.c src/decomp

# 3. Classify the 13,999 "stub" functions by their ELF opcodes
python tools/classify_stubs.py SLUS_206.49 src/decomp

# 4. Score features / call graph / leaf ranking
python tools/score_functions.py

# 5. Build the master symbol registry
python tools/make_registry.py

# 6. Infer function signatures + anonymous structs from the binary
python tools/infer_types.py SLUS_206.49 src/decomp

# 7. Propagate types, promote headers, compose substructs, colour hub clusters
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

Toolchain note: the retail ELF is **little-endian** (`r5900el`), not an
endian-swapped copy. Byte-exact codegen needs the original ee-gcc **2.96**
("GCC2096" / SCE2700); a Win32-native era-correct fallback is SN ProDG
ee-gcc 2.95.3 (`CNK_SN_GCC`), while modern ps2dev GCC 15 is syntax/ABI-only.
See `docs/11_BUILD.md` before interpreting a DIFF match.

### Posdata

Threre are some things (like the UV Maps, some names and missplacements) that won't export properly, but they're kinda easy to fix
If someone can fix it, please open a Pull request!

I know the actual engine used for the game was, supposedly, the Intrinsic Alchemy 3.0, but on the game the archived name was "Velocity", probably a codename or a different pipeline of the engine

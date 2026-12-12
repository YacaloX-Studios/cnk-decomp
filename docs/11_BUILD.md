# 11 - Build environment, toolchains and byte-exact matching

Two related goals, often confused:

1. **Header validation** (roadmap step 4): `cc -Iinclude/engine validate_headers.c`
   (or an EE cross) compiles the recovered headers with zero errors, so the
   promoted struct layouts are self-consistent and pinned to the offsets the
   binary actually reads (`_Static_assert`, e.g. `Unknown_a0_4_8` at `+0x4/+0x8`).
2. **Byte-exact matching** (roadmap step 5): recompile each hand-recovered C
   body, dump its `.text`, and require both size **and** sha256 to equal the
   frozen baseline slice. This is what feeds the decomp.dev badge.

> **Endianness correction:** `SLUS_206.49` is a genuine **little-endian** MIPS
> ELF (`data=1`, `e_flags=0x20924000`, EE boots LE; ps2dev target
> `mips64r5900el-ps2-elf`). Earlier notes describing an "endian-swapped copy"
> were wrong. Candidate bytes are compared to baseline bytes directly; no
> swapping is done anywhere in `match_check.py`.

## Compiler tiers (`tools/recompile_match.py`, best wins)

| tier | compiler | what it proves |
|---|---|---|
| HOST | `gcc` / `clang` / `cc` (also `zig cc` without `-target`) | C syntax/layout only - no comparable bytes |
| MIPS | `mips64r5900el-ps2-elf-gcc` / `ee-gcc` (ps2dev), `mips*-linux-gnu-gcc`, or `zig cc -target mips-linux-gnu` | size/ABI sanity; not the 2003 codegen |
| SN-EE | SN Systems ProDG `ee-gcc 2.95.3-EE` (Win32 PE, native here) | era-correct LE MIPS codegen; closest available approximation |
| EE / GCC2096 | `ee-gcc 2.96` ("GCC2096", SCE2700 SDK) | the only tier that can reach EXACT |

The retail binary self-identifies its build tools in strings:
`EE Ver.* Build:Apr 16 2003` + `Append: GCC2096 SCE2700`.

### Era-correct toolchain details

- **SN ProDG 2.95.3** (`ee-gcc2.95.3-136.tar.gz`, sha256
  `3b6ae6897229ad005aaf1b0afaa1f3cb46e74b4c21a42e01130c07c0c598067f`,
  verified) is installed at `F:\Descargas\ee-gcc2.95.3-136\`. Auto-detected by
  `recompile_match.py` (env `CNK_SN_GCC` -> `tools/toolchains/...` -> that path ->
  temp). It compiles with `-B<sn-lib> -I tools/sn_include -G0 -O<n>`; GCC 2.95
  has no `-ffunction-sections`, so functions are sliced from the object symtab
  and candidate bins are zero-padded to baseline size. `tools/sn_include/stdint.h`
  exists because that toolchain ships no libc headers.
- **Modern ps2dev EE** (GCC 15.2.0) lives at
  `F:\Descargas\ps2dev-windows-latest.tar\ps2dev`. Its 32-bit PE exes need MSYS2
  **i686** DLLs next to them (`libgmp-10`, `libiconv-2`, `libisl-23`, `libmpc-3`,
  `libmpfr-6`, `libwinpthread-1`, `libzstd`, `libgcc_s_dw2-1`, `libstdc++-6`).
  Add `...\ps2dev\ee\bin` to `PATH`; default driver flags are `-march=r5900
  -mhard-float -msingle-float -mno-llsc -mno-shared -mplt`.
- **GCC2096 cc1** - canonical archive
  `https://github.com/decompme/compilers/releases/download/compilers/ee-gcc2.96.tar.xz`,
  sha256 `0590d2ca9da8f5903889d66761220d14b47a8d14ba987ca53db84a1650a1fd0a`
  (verified). Contents are **Linux i386 ELF** (`cc1`, `cc1plus`, `cpp0`,
  `ee-as`, `ee-cpp`), so they need `libc6:i386` on Linux. The CI `match` job
  (`.github/workflows/build.yml`) installs that runtime on `ubuntu-latest`,
  verifies the sha256, extracts the archive and runs the `-O2/-O1/-O0` sweep -
  no local WSL2 install or retail ELF required. Local WSL2 + `libc6:i386` is
  still the way to reproduce it by hand. The Win32 ProDG fallback is 2.95.3,
  not 2.96.

## Quick start

```powershell
python tools/build_check.py                 # host tier; prints exact command, exits 2 if none
make check                                  # host via Makefile
make check-ee EE_CC=/path/to/ee-gcc          # when a ps2dev SDK exists
python tools/build_check.py --no-warn        # suppress -Wall/-Wextra noise
# zig cc / mips cross tiers are selected by tools/recompile_match.py, not build_check.py

python tools/match_baseline.py SLUS_206.49   # (re)freeze baseline if ELF changes
python tools/match_check.py --self           # sanity: 100% parity by construction
make match                                  # recompile_match.py + per-function parity
python tools/recompile_match.py -O2 --no-check --fail-on-error `
    --candidate-dir build/match/candidate-O2
python tools/merge_match_candidates.py --out-dir build/match/candidate-best `
    build/match/candidate-O2 build/match/candidate-O1 build/match/candidate-O0
python tools/generate_objdiff_config.py      # objdiff.json for decomp.dev
python tools/decomp_progress.py --candidate build/match/candidate-best `
    --out build/SLUS_206.49/report.json
```

`tools/build_check.py` prints the resolved compiler and emits a readable FATAL
message when no toolchain is present - the "fail loud" gap this step is meant to
expose. `make match` auto-resolves the best tier; its output labels each file
`COMPILED`, `EXACT`, `SIZE-ONLY`, `DIFF` or `MISSING`. Multi-function recovery
files map `f1/f2 -> addresses` via `raw address:` / `fN @ 0x...` header comments,
in definition order.

## Status at `4f0f64a`

- **Header check:** green on host `gcc`.
- **Recovered C:** 6 files -> 7 candidate bins (`FUN_0053fd80.c` has two functions).
- **SN-EE -O2:** 6/6 compile, 4 SIZE-ONLY, 2 DIFF, 0 EXACT. The gap is
  instruction selection (e.g. `FUN_00114cf0` wants `lui $v1` + store in the
  `jr` delay slot); see `docs/09_ROADMAP.md`.
- **CI GCC2096 sweep:** `.github/workflows/build.yml` now runs the real 2.96
  cc1 on `ubuntu-latest` for `-O2`, `-O1` and `-O0`, merges the best bins and
  feeds them to `decomp_progress.py`. The badge reflects the CI result, not the
  local SN approximation.
- **decomp.dev report:** `build/SLUS_206.49/report.json` = 0.00% matched over
  14,439 functions / 5,287,196 bytes (no candidate is byte-exact yet).

## What "green" buys

- `types.h`, `signatures.h`, `logic_signatures.h`, `substruct_seeds.h` and
  `recovered_structs.h` are mutually consistent C - nothing hand-authorable
  silently diverges.
- Struct layouts are pinned via `_Static_assert` to the offsets the binary
  reads, so any later field edit that shifts an offset fails CI instead of
  corrupting the decomp.
- A green **match** additionally proves the recovered C reproduces the retail
  instruction bytes, which is what advances the progress badge.

## Outputs

| file | content |
|---|---|
| `include/engine/validate_headers.c` | compile-time TU with layout asserts |
| `tools/build_check.py` | compiler resolution + FATAL "no toolchain" report |
| `Makefile` | `check`, `check-ee`, `match`, `clean` targets |
| `include/engine/*.h` | promoted structs, seeds, prototypes, recovered drafts |
| `src/decomp/analysis/match_baseline.csv` | frozen per-function bytes + sha256 |
| `src/decomp/analysis/recompiled/candidate/<addr>.bin` | recompiled candidates (default dir) |
| `build/match/candidate-O{2,1,0}/<addr>.bin` | CI per-optimization sweep |
| `build/match/candidate-best/<addr>.bin` | merged bins, EXACT candidates preferred |
| `build/<version>/report.json` | versioned decomp.dev report (see `docs/12_CI_PROGRESS.md`) |

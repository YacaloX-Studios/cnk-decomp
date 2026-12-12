# 12 - CI, objdiff config and decomp.dev progress reporting

This document records the current (as of commit `4f0f64a`) build/CI setup that
publishes the [decomp.dev](https://decomp.dev/YacaloX-Studios/cnk-decomp) badge:

![Progress](https://decomp.dev/YacaloX-Studios/cnk-decomp.svgamode=shield&measure=matched_code_percent&label=Matched)

The layout follows the versioned pattern used by
[doldecomp/melee](https://github.com/doldecomp/melee/): a `matrix.version`
(`SLUS_206.49`), a report at `build/<version>/report.json`, and an artifact
named `<VERSION>_report`. The old flat `build/report.json` path is no longer
what CI uploads (the generator still defaults to it for local runs).

## 1. Workflows

| file | triggers | job |
|---|---|---|
| `.github/workflows/build.yml` | push, PR, `workflow_dispatch` | `match`: install i386 libc, fetch/verify ee-gcc 2.96, recompile recovered C at `-O2/-O1/-O0`, merge candidate bins, upload `SLUS_206.49_candidate`; `build`: syntax-check all `tools/*.py`, smoke-regenerate analysis, host C header check, generate objdiff config, generate + upload versioned report from the merged candidate, optional decomp.dev POST |
| `.github/workflows/decomp-ci.yml` | push, PR | same tool syntax + analysis smoke and host header check, as a focused gate |

`build.yml` specifics:

- `concurrency` group `build-${{ github.ref }}`: a new push cancels the
  in-flight run for that ref; `moreter` is never cancelled so its report always
  finishes.
- `match` runs on `ubuntu-latest`; it adds the i386 architecture, installs
  `libc6:i386`, downloads `ee-gcc2.96.tar.xz` from the decompme release,
  verifies sha256 `0590d2ca...0a1fd0a`, extracts it and puts `bin/` on
  `GITHUB_PATH`. `recompile_match.py` adds `-B` for both
  `lib/gcc-lib/ee/2.96-ee-001003-1/` (cc1/cpp0) and `ee/bin/` (unprefixed
  `as`), because the 2.96 specs invoke bare tool names.
- The sweep writes `build/match/candidate-O{2,1,0}/`; `tools/merge_match_candidates.py`
  builds `build/match/candidate-best/`, preferring any bin whose size + sha256
  already match the baseline. The whole `build/match` tree is uploaded as
  `SLUS_206.49_candidate` (14-day retention).
- `match_check.py --verbose --hex` runs on each `candidate-O{2,1,0}` dir and on
  `candidate-best`, writing the per-function EXACT/SIZE-ONLY/DIFF table plus the
  candidate bytes to `build/match/match_check.log`. The `publish match summary`
  step copies it to the job summary and creates a public `match summary` check
  run (job logs themselves need admin rights to download), which is how the
  hex of a non-EXACT candidate can be diffed against the retail ELF locally.
  The step is `continue-on-error` so fork PRs with a read-only token still pass.
- `build` has `needs: match` and `if: ${{ !cancelled() }}`: a failed match is
  loud but does not suppress the report/artifact (it falls back to a 0%
  candidate). The candidate artifact is downloaded only when `match` succeeded.
- `strategy.matrix.version: [SLUS_206.49]`, `fail-fast: false`; Python 3.12.
- Report step prefers `objdiff-cli report generate -o build/<version>/report.json`
  when that binary exists, otherwise falls back to
  `tools/decomp_progress.py --candidate build/match/candidate-best`.
- Upload uses `actions/upload-artifact@v4` with `name: SLUS_206.49_report` and
  `if-no-files-found: error`.
- Publish step is gated by `if: env.DECOMP_DEV_TOKEN != ''` (no-op in forks).
  It POSTs the report JSON to
  `https://decomp.dev/api/YacaloX-Studios/cnk-decomp/report`. Normally the
  decomp.dev GitHub App polls the artifact; the POST is only a fallback.

## 2. objdiff config (`tools/generate_objdiff_config.py` / `objdiff.json`)

Regenerateble, committed config following the objdiff schema:

```powershell
python tools/generate_objdiff_config.py --check   # verify units cover the baseline
python tools/generate_objdiff_config.py           # write objdiff.json
```

Current config:

- `$schema` -> objdiff `config.schema.json`; `custom_make: ninja`;
  `build_target`/`build_base` false (no splat build yet).
- `watch_patterns`: `src/decomp/recovered/**/*.c`, `include/engine/**/*.h`.
- `progress_categories`: `[{id: code, name: Code}]`.
- `units`: one synthetic `main` unit -
  `target_path: expected/build/SLUS_206.49.o`,
  `base_path: build/src/main.o` when at least one recovered `.c` exists,
  otherwise `null`. Per-function units are a future step once a splat config
  (`configure.py` / yaml) exists. Re-run `--check` after adding a recovered file.

If migrating to splat, enable full object output so objdiff can measure whole
translation units rather than one `.s` per function:

```bash
--make-full-disasm-for-code
```

## 3. Report schema (`tools/decomp_progress.py`)

The generator reads `src/decomp/analysis/match_baseline.csv` as the source of
truth for `total_code` and counts EXACT matches from a candidate directory of
`<addr>.bin` files (default
`src/decomp/analysis/recompiled/candidate/`, i.e. what `recompile_match.py`
emits). With no candidate the report is a valid 0% baseline.

```json
{
  "timestamp": 1788821523,
  "git_hash": "8c84e25...",
  "categories": [{
    "id": "code", "name": "Code",
    "measures": {
      "matched_code": 0, "total_code": 5287196,
      "matched_code_percent": 0.0,
      "matched_functions": 0, "total_functions": 14439,
      "matched_functions_percent": 0.0
    }
  }],
  "measures": { "...": "same values, top-level alias for the badge" },
  "version": 1
}
```

Only a candidate whose **size and sha256 both** match the baseline counts as
matched, so the badge cannot advance on a size-only or DIFF function.

Local reproduction:

```powershell
python tools/decomp_progress.py --out build/SLUS_206.49/report.json
python tools/decomp_progress.py --candidate src/decomp/analysis/recompiled/candidate `
    --out build/SLUS_206.49/report.json
python tools/decomp_progress.py --check     # asserts 100% with a fully matched candidate
```

Current generated report (`build/` is gitignored; CI rebuilds it from scratch):
the CI `match` job now compiles with the real GCC2096 cc1 and feeds the merged
candidate to the generator. Until a function is byte-exact the report stays at
**0.00%** matched (14,439 functions, 5,287,196 bytes); the SN ProDG 2.95.3
result remains the local approximation (`docs/11_BUILD.md`,
`docs/09_ROADMAP.md`).

## 4. Registering the project with decomp.dev

1. Create the project at decomp.dev -> *Manage -> New* (slug
   `YacaloX-Studios/cnk-decomp`).
2. Install its **GitHub App** on the repo/org (Settings -> GitHub Apps ->
   decomp.dev -> Install).
3. Add secret `DECOMP_DEV_TOKEN` (scope `report:write`) in
   *Settings -> Secrets and variables -> Actions*.
4. `build.yml` then publishes automatically; the bot comments the progress
   delta on PRs. Without the token CI stays green.

Custom report shapes / badge variants can be explored at the
[decomp.dev API explorer](https://decomp.dev/api), e.g.
`https://decomp.dev/YacaloX-Studios/cnk-decomp.svgamode=shield&measure=matched_code_percent`.

### Token hygiene

`.gitignore` excludes `config.yml`, `.github/workflows/config.yml`, `db.sqlite`
and `jobs.sqlite` (local server state) so a token cannot be committed by
accident. A GitHub PAT was leaked in commit `00d1b90` and later removed in
`af68137`; deleting a secret from a file is **not** enough - revoke it at
<https://github.com/settings/tokens>. Never place the token in a workflow file;
only reference `secrets.DECOMP_DEV_TOKEN`.

## 5. End-to-end loop

```powershell
# recover a function: asm -> C -> compile -> match
python tools/recovery_sheets.py
python tools/recovery_asm.py 0x0045d6f0
# ... write src/decomp/recovered/FUN_0045d6f0.c, set REV=1 in recovery_ledger.csv ...
make match

# sweep the optimization levels and merge the best bins
python tools/recompile_match.py -O2 --no-check --fail-on-error `
    --candidate-dir build/match/candidate-O2
python tools/merge_match_candidates.py --out-dir build/match/candidate-best `
    build/match/candidate-O2 build/match/candidate-O1 build/match/candidate-O0

# publish the resulting progress
python tools/generate_objdiff_config.py --check
python tools/decomp_progress.py --candidate build/match/candidate-best `
    --out build/SLUS_206.49/report.json
```

CI runs the same checks on every push/PR (including the GCC2096 sweep) and
stores the report as `SLUS_206.49_report`, which is what the decomp.dev badge
consumes.

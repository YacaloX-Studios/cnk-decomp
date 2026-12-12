# ELF Analysis: SLUS_206.49

> **Status (corrected in `docs/07_EXECUTABLES.md`):** byte-exact measurements from the real binary - 6,234,672 bytes, `e_machine=MIPS`, `e_flags=0x20924000` (R5900), `e_entry=0x00108D28`, LOAD segment at `0x00100000`. The file is a genuine **little-endian** MIPS ELF (`data=1`, `r5900el`): the EE boots in little-endian mode and the ps2dev target is `mips64r5900el-ps2-elf`. Earlier notes claiming an "endian-swapped copy" were incorrect: no bytes are swapped when comparing candidates against the baseline. `tools/analyze_elf.py` keeps both-endianness decoding as a diagnostic.

## Basic Information

- **File:** `SLUS_206.49`
- **Platform:** PlayStation 2 (EE MIPS R5900)
- **Size:** 6,234,672 bytes
- **Game ID:** SLUS-20649 (USA)
- **Region:** NTSC

## Ghidra Setup

### Step 1: Install plugins

1. Download [EmotionEngineReloaded](https://github.com/abelbriggs1/ghidra-emotionengine-reloaded)
2. Install it in `%GHIDRA_DIR%/Extensions/Ghidra/`
3. The plugin adds support for:
   - EE MMI (Multiply-Accumulate) instructions
   - VU0 macro mode
   - PS2SDK data types

### Step 2: Import the ELF

1. Ghidra -> File -> Import File -> select `SLUS_206.49`
2. Language: **MIPS:LE:32:default** (or R5900/R5900EL if available). Big-endian import was an early note error: the ELF is LE.
3. In Analysis Options:
   - Enable: **Data Reference**, **Function ID**, **Decompiler**
   - Disable: **Call-Fixup** (can cause problems with MIPS delay slots)

### Step 3: Import PS2 SDK symbols

Standard PS2 kernel symbols can be imported from:
- `ps2sdk/include/symbols.h`
- PCSX2 `.mdebug` symbol data (when available)

### Kernel functions to look for

```c
// Initialization
sceGsResetGraph()       // Initialize GS
sceGsPutIMR()           // Configure IMR register
sceDmaReset()           // Initialize DMA

// Asset loading
sceCdRead()             // Read DVD sector
sceCdSearchFile()       // Find file on disc
sceSifLoadModule()      // Load IRX module

// Audio
sceSifSetDma()          // DMA transfer
sceSifWriteBackDCache() // Cache sync

// I/O
scePadGetState()        // Controller state
scePadRead()            // Read input
```

## Analysis Strategy

### 1. Locate strings

Search `.rodata` for strings such as:
- `.igb`, `.vag`, `.tga`, `.gfc` (file formats)
- `earth1`, `barin1`, `crash` (asset names)
- `STBL`, `VAGp` (magic numbers)
- Track, character, and power-up names

### 2. Identify loading functions

Look for:
- Functions that reference `.gfc` / `.gob` strings
- STBL parsing routines (`STBL` magic check)
- zlib decompression (`0x78 0x9C` / inflate paths)
- IGB parsing (`0xFADA` magic)

### 3. Identify the game loop

The main loop typically:
1. Reads controller input (`scePadRead`)
2. Updates game state (physics, AI)
3. Renders the scene (DMA to GS)
4. Waits for VSync

### 4. Map subsystems

| Subsystem | What to look for |
|-----------|------------------|
| File loading | `sceCdRead`, `STBL` strings |
| Rendering | `sceGs*`, DMA chains, GIF packets |
| Audio | `VAGp`, `sceSif*` for IOP |
| Input | `scePadRead`, `libpad` |
| Physics | Floating-point loops, collision math |
| AI | State machines, waypoint tables |

## Toolchain Evidence

The binary identifies its build tools in embedded strings:
- `EE Ver.* Build:Apr 16 2003`
- `Append: GCC2096 SCE2700`

This is the basis for the GCC 2.96 / SCE 2700 matching tier documented in `docs/11_BUILD.md`.

## Current Decomp Status

- 14,439 functions inventoried (440 real / 13,999 stubs).
- 214 real functions contain actual logic; 226 are pseudo-stubs.
- 6 hand-recovered C files (7 candidate bins) are in the matching loop.
- Byte-exact matches: 0 / 14,439 (baseline/report pipeline is in place).

See `docs/07_EXECUTABLES.md`, `docs/08_SUBSYSTEMS.md`, `docs/09_ROADMAP.md`, and `docs/10_TYPES.md` for the detailed executable/type/recovery state.

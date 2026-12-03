#!/usr/bin/env python
"""Phase 4E - recompile recovered .c bodies and measure parity.

The final loop of Roadmap step 5: compile every hand-recovered function in
src/decomp/recovered/ into bytes, drop them into candidate/<addr>.bin and
run tools/match_check.py against the frozen match_baseline.csv so the
progress bar is measurable per function (EXACT / SIZE-ONLY / DIFF / MISSING).

Compiler tiers (auto-resolved, best wins):
    SN ProDG ee-gcc 2.95.3-EE (Win32, era-correct LE MIPS)   -> near-era bytes
    mips64r5900el-ps2-elf-gcc / ee-gcc  (ps2dev EE cross, LE MIPS R5900) -> real bytes
    mips-linux-gnu-gcc / mipsel-linux-gnu-gcc / zig cc       -> o32 MIPS bytes
    gcc / clang / cc                                         -> syntax-only
The retail ELF is little-endian (r5900el); there is no byte swapping anywhere.
The EE tier is the only one that can ever produce EXACT; the MIPS tier gives
a size/ABI sanity check; the host tier only proves the C compiles clean.

Byte extraction: each file compiles as its own TU with -ffunction-sections,
then objcopy dumps each function's section to candidate/<addr>.bin. Addresses
come from the header comment ("raw address: 0x...", "N @ 0x..."), mapping in
order to the symbol list for multi-function files (FUN_x_a, FUN_x_b, ...).

Usage:
    python tools/recompile_match.py            # build candidate/ + run match_check
    python tools/recompile_match.py --no-check # build candidate/ only
    python tools/recompile_match.py -O2 --candidate-dir build/match/candidate-O2
    python tools/recompile_match.py --fail-on-error   # CI: non-zero on any gap

When several recovered functions fall inside one baseline symbol span (the
Ghidra registry groups adjacent functions, e.g. 0x0053fd80 = 112 B covers
FUN_0053fd80_a + FUN_0053fd80_b), the fragments are assembled into the full
baseline row before the size/sha256 check.
"""
import argparse
import os
import re
import shutil
import struct
import subprocess
import sys
import io

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REC = os.path.join(ROOT, "src", "decomp", "recovered")
OUT = os.path.join(ROOT, "src", "decomp", "analysis", "recompiled")
RDIR = os.path.join(OUT, "candidate")
TOOLS = os.path.join(ROOT, "tools")
CSTD = "c11"

CC_TIERS = [("mips64r5900el-ps2-elf-gcc", ["-ffunction-sections"]),
            ("ee-gcc", ["-ffunction-sections"]),
            ("mips-linux-gnu-gcc", ["-ffunction-sections"]),
            ("mipsel-linux-gnu-gcc", ["-ffunction-sections"]),
            ("gcc", []), ("clang", []), ("cc", [])]

OBJ_TIERS = ["mips64r5900el-ps2-elf-objcopy", "ee-objcopy",
             "mips-linux-gnu-objcopy", "mipsel-linux-gnu-objcopy"]

# SN Systems ProDG ee-gcc 2.95.3-EE (Win32 PE, era-correct codegen, LE MIPS).
# Search order: env override, repo-local, stable download location, temp.
SN_GCC_CANDIDATES = [
    os.path.join(ROOT, "tools", "toolchains", "ee-gcc2.95.3-136", "bin", "ee-gcc.exe"),
    r"F:\Descargas\ee-gcc2.95.3-136\bin\ee-gcc.exe",
    r"C:\Users\Admin\AppData\Local\Temp\opencode\ee-gcc2.95.3\bin\ee-gcc.exe",
]
SN_INCLUDE = os.path.join(TOOLS, "sn_include")


def which(name):
    p = shutil.which(name)
    return p


def load_csv(path):
    import csv
    import io
    with io.open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def addr_map(path):
    """(function_name -> addr) for everything defined in the .c.

    "raw address: 0x..." names the primary symbol; multi-function files
    annotate each sub-function ("f1 @ 0x0053fd80", "f2 @ 0x0053fda0") and
    name them FUN_x_a, FUN_x_b... The suffix maps to the fN annotation;
    a symbol without a suffix maps to the raw address.
    """
    with open(path, encoding="utf-8") as f:
        txt = f.read()
    raw = re.findall(r"raw address: 0x([0-9a-fA-F]{8})", txt)
    base = int(raw[0], 16) if raw else None
    sub = {int(k): int(v, 16) for k, v in
           re.findall(r"f(\d+) @ 0x([0-9a-fA-F]{8})", txt)}
    fns = re.findall(r"\b(FUN_[0-9a-fA-F]{8}(?:_[a-z0-9]+)?)\s*\(", txt)
    out = {}
    for fn in fns:
        m = re.match(r"FUN_[0-9a-fA-F]{8}_([a-z0-9]+)$", fn)
        if m and sub:
            idx = ord(m.group(1)) - ord('a') + 1
            if idx in sub:
                out[fn] = sub[idx]
                continue
        if base is not None and not sub:
            out[fn] = base
    return out


def elf_sections(data):
    """[(name, bytes)] for an ELF object (32/64-bit, either endianness)."""
    if data[:4] != b"\x7fELF":
        return []
    cls = data[4]
    endian = "little" if data[5] == 1 else "big"
    if cls == 1:
        shoff = int.from_bytes(data[0x20:0x24], endian)
        shentsz = int.from_bytes(data[0x2e:0x30], endian)
        shnum = int.from_bytes(data[0x30:0x32], endian)
        shstr = int.from_bytes(data[0x32:0x34], endian)
    else:
        shoff = int.from_bytes(data[0x28:0x38], endian)
        shentsz = int.from_bytes(data[0x3a:0x3c], endian)
        shnum = int.from_bytes(data[0x3c:0x40], endian)
        shstr = int.from_bytes(data[0x40:0x44], endian)
    secs = []
    for i in range(shnum):
        off = shoff + i * shentsz
        if cls == 1:
            name_off = int.from_bytes(data[off:off + 4], endian)
            fl = int.from_bytes(data[off + 8:off + 12], endian)
            sec_off = int.from_bytes(data[off + 0x10:off + 0x14], endian)
            sec_sz = int.from_bytes(data[off + 0x14:off + 0x18], endian)
        else:
            name_off = int.from_bytes(data[off:off + 4], endian)
            fl = int.from_bytes(data[off + 8:off + 16], endian)
            sec_off = int.from_bytes(data[off + 0x18:off + 0x20], endian)
            sec_sz = int.from_bytes(data[off + 0x20:off + 0x28], endian)
        secs.append((i, name_off, fl, sec_off, sec_sz))
    str_sh = secs[shstr]
    strtab = data[str_sh[3]:str_sh[3] + str_sh[4]]
    out = []
    for i, name_off, fl, sec_off, sec_sz in secs:
        if not (fl & 2):  # SHF_ALLOC
            continue
        end = strtab.find(b"\x00", name_off)
        name = strtab[name_off:end].decode("ascii", "replace")
        out.append((name, data[sec_off:sec_off + sec_sz]))
    return out


def extract_from_elf(data, sec):
    for name, blob in elf_sections(data):
        if name == sec:
            return blob
    return None


def elf_symbols(data):
    """[(name, value, size, type)] STT_FUNC/STT_OBJECT globals from an ELF32 object."""
    if data[:4] != b"\x7fELF" or data[4] != 1:
        return []
    endian = "<" if data[5] == 1 else ">"
    shoff = int.from_bytes(data[0x20:0x24], "little")
    shentsz = int.from_bytes(data[0x2e:0x30], "little")
    shnum = int.from_bytes(data[0x30:0x32], "little")
    secs = []
    for i in range(shnum):
        off = shoff + i * shentsz
        name_off, fl = struct.unpack_from(endian + "II", data, off)
        sec_off, sec_sz = struct.unpack_from(endian + "II", data, off + 0x10)
        secs.append((i, name_off, fl, sec_off, sec_sz))
    def blob(i):
        _, _, _, o, sz = secs[i]
        return data[o:o + sz]
    syms = []
    for i, name_off, fl, o, sz in secs:
        if fl & 2 or (i == 0):  # skip non-alloc? symtab is not alloc; use type instead
            pass
    # find SHT_SYMTAB (type 2) and its linked strtab
    symtab_i = None
    for i in range(shnum):
        off = shoff + i * shentsz
        sh_type = int.from_bytes(data[off + 4:off + 6], "little")
        if sh_type == 2:
            symtab_i = i
            break
    if symtab_i is None:
        return []
    link = int.from_bytes(data[shoff + symtab_i * shentsz + 24:
                               shoff + symtab_i * shentsz + 26], "little")
    strtab = blob(link)
    tab = blob(symtab_i)
    for j in range(0, len(tab) - len(tab) % 16, 16):
        name32, val, size_, info, _oth, _sh = struct.unpack(endian + "IIIBBH", tab[j:j + 16])
        if (info & 0xf) not in (1, 2) or name32 == 0:  # STT_OBJECT / STT_FUNC
            continue
        end = strtab.find(b"\x00", name32)
        nm = strtab[name32:end].decode("ascii", "replace")
        syms.append((nm, val, size_, info & 0xf))
    return syms


def write_candidate_bins(fragments, base_sizes, cand_dir):
    """Assemble per-symbol fragments into baseline spans and write <addr>.bin.

    A baseline row can cover several recovered functions (the Ghidra registry
    groups adjacent symbols), so fragments are placed at their offset inside
    the row.  Returns (bins_written, partial_spans) where partial_spans is a
    list of (addr, covered_bytes, size) for rows not fully covered.
    """
    emitted = set()
    partial = []
    written = 0
    for addr, size in sorted(base_sizes.items()):
        inside = sorted((fa, fb) for fa, fb in fragments.items()
                        if addr <= fa < addr + size)
        if not inside:
            continue
        if len(inside) == 1 and inside[0][0] == addr and len(inside[0][1]) == size:
            buf = inside[0][1]
        else:
            buf = bytearray(size)
            mask = bytearray(size)
            for fa, fb in inside:
                off = fa - addr
                n = min(len(fb), size - off)
                buf[off:off + n] = fb[:n]
                mask[off:off + n] = b"\x01" * n
            buf = bytes(buf)
            if not all(mask):
                partial.append((addr, sum(mask), size))
        with open(os.path.join(cand_dir, "0x%08x.bin" % addr), "wb") as f:
            f.write(buf)
        written += 1
        emitted.update(fa for fa, _ in inside)

    # Keep any fragment outside a baseline span at its own address for
    # inspection (match_check ignores addresses absent from the baseline).
    for fa, fb in sorted(fragments.items()):
        if fa in emitted:
            continue
        with open(os.path.join(cand_dir, "0x%08x.bin" % fa), "wb") as f:
            f.write(fb)
        written += 1
    return written, partial


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-check", action="store_true",
                    help="build candidate/ but do not run match_check")
    ap.add_argument("--candidate-dir", default=RDIR,
                    help="output directory for <addr>.bin (default: %s)" % RDIR)
    ap.add_argument("--fail-on-error", action="store_true",
                    help="exit non-zero on compile/dump failures or empty output")
    ap.add_argument("-O", dest="opt", default="0",
                    help="optimization level (default 0; try -O2 for size signal)")
    args = ap.parse_args()

    cc = None
    cc_flags = []
    sn_gcc = os.environ.get("CNK_SN_GCC") or next(
        (p for p in SN_GCC_CANDIDATES if os.path.isfile(p)), None)
    if sn_gcc:
        cc = sn_gcc
    else:
        for name, flags in CC_TIERS:
            if which(name):
                cc = name
                cc_flags = flags
                break

    # zig cc: one-binary cross toolkit (host or mips-linux-gnu big-endian).
    zig = None if sn_gcc else which("zig")

    if not cc and not zig:
        sys.stderr.write("no C compiler found - nothing to compile.\n"
                         "  host: install gcc/clang, or put zig on PATH\n"
                         "  EE:   install ps2dev (mips64r5900el-ps2-elf-gcc) - best tier\n"
                         "  SN:   set CNK_SN_GCC=<...ee-gcc.exe> - era-correct tier\n")
        sys.exit(2)

    objcopy = None
    for name in OBJ_TIERS:
        if which(name):
            objcopy = name
            break

    is_sn = bool(sn_gcc) and cc == sn_gcc
    if is_sn:
        tier = "SN-EE"
    elif cc in ("ee-gcc", "mips64r5900el-ps2-elf-gcc"):
        tier = "EE"
    else:
        tier = "MIPS" if zig or cc and "mips" in cc else "HOST"
    print("compiler tier: %s%s" % (
        tier,
        " (SN ProDG 2.95.3)" if is_sn else (" (via zig cc)" if zig else " (%s)" % cc)))

    # ee-gcc 2.96 (Linux i386 build) keeps cc1 in <prefix>/lib/gcc-lib/ee/
    # 2.96-ee-001003-1/.  The driver normally finds it relative to its own
    # path, but -B makes the lookup explicit (and survives symlinked installs).
    cc_path = cc if os.path.isabs(cc) else which(cc)
    ee_b = []
    if tier == "EE" and cc == "ee-gcc" and cc_path:
        prefix = os.path.dirname(os.path.dirname(os.path.abspath(cc_path)))
        libdir = os.path.join(prefix, "lib", "gcc-lib", "ee",
                              "2.96-ee-001003-1")
        bindir = os.path.join(prefix, "ee", "bin")
        # The 2.96 specs invoke bare `cc1`, `cpp0` and `as` (not ee-*), so
        # both the compiler lib dir and the unprefixed assembler dir need -B.
        if os.path.isdir(libdir):
            ee_b.append("-B" + libdir + os.sep)
        if os.path.isdir(bindir):
            ee_b.append("-B" + bindir + os.sep)
        if ee_b:
            print("ee-gcc 2.96 support dirs: %s" % ", ".join(ee_b))

    # baseline sizes for zero-padding candidate bins (linker alignment parity)
    base_sizes = {}
    bl_csv = os.path.join(ROOT, "src", "decomp", "analysis", "match_baseline.csv")
    if os.path.exists(bl_csv):
        import csv as _csv
        with io.open(bl_csv, encoding="utf-8", newline="") as f:
            for row in _csv.DictReader(f):
                try:
                    base_sizes[int(row["address"], 16)] = int(row["size"])
                except (KeyError, ValueError):
                    pass

    cand_dir = args.candidate_dir
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(cand_dir, exist_ok=True)
    for f in os.listdir(cand_dir):
        if f.endswith(".bin"):
            os.remove(os.path.join(cand_dir, f))

    files = sorted(os.listdir(REC))
    printed = []
    fragments = {}       # addr -> raw function bytes
    n_ok = 0
    n_fail = 0
    n_dump_fail = 0
    for fn in files:
        if not fn.endswith(".c"):
            continue
        src = os.path.join(REC, fn)
        ob = os.path.join(OUT, fn[:-2] + ".o")
        amap = addr_map(src)
        if is_sn:
            sn_lib = os.path.join(os.path.dirname(os.path.dirname(cc)),
                                  "lib", "gcc-lib", "ee", "2.95.3") + os.sep
            cmd = [cc, "-B" + sn_lib, "-I", SN_INCLUDE,
                   "-I", os.path.join(ROOT, "include", "engine"),
                   "-G0", "-O" + args.opt, "-c", "-o", ob, src]
        elif zig:
            target = "-target" if "mips" in tier or tier == "ZIG" else ""
            cmd = [zig, "cc", "-I", os.path.join(ROOT, "include", "engine"),
                   "-std=" + CSTD, "-O" + args.opt, "-c", "-o", ob, src,
                   "-ffunction-sections"]
            if tier == "MIPS":
                cmd += ["-target", "mips-linux-gnu", "-mabi=32"]
        elif tier == "EE":
            # ee-gcc 2.96 (GCC2096/SCE2700) predates -std=c11 and ships no libc
            # headers; use the repo mini stdint + the era's gnu89 dialect.
            # -G0 matches retail absolute global addressing (lui/addiu, no $gp
            # small-data), and -ffunction-sections gives one .text.<sym> each.
            cmd = [cc] + ee_b + [
                   "-I", SN_INCLUDE,
                   "-I", os.path.join(ROOT, "include", "engine"),
                   "-std=gnu89", "-G0",
                   "-O" + args.opt, "-c", "-o", ob, src] + cc_flags
        else:
            cmd = [cc, "-I", os.path.join(ROOT, "include", "engine"),
                   "-std=" + CSTD, "-O" + args.opt, "-c", "-o", ob, src] + cc_flags
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            n_fail += 1
            printed.append("COMPILE-FAIL  %-20s %s" %
                           (fn, (r.stderr or "").strip().splitlines()[:1]))
            continue
        n_ok += 1
        bytes_ok = 0
        if tier != "HOST":
            with io.open(ob, "rb") as f:
                ob_data = f.read()
            syms = {nm: (val, sz) for nm, val, sz, _t in elf_symbols(ob_data)}
            for sym, addr in amap.items():
                sec = ".text." + sym
                blob = extract_from_elf(ob_data, sec) if not objcopy else None
                if objcopy and not blob:
                    tmp = ob + ".dump"
                    r2 = subprocess.run(
                        [objcopy, "--dump-section", "%s=%s" % (sec, tmp), ob],
                        capture_output=True, text=True)
                    if r2.returncode == 0 and os.path.exists(tmp) and \
                            os.path.getsize(tmp) > 0:
                        blob = open(tmp, "rb").read()
                    if os.path.exists(tmp):
                        os.remove(tmp)
                if not blob and sym in syms:
                    val, sz = syms[sym]  # symtab slice (SN objects: single .text)
                    for sname, sblob in elf_sections(ob_data):
                        if sname == ".text":
                            blob = sblob[val:val + sz]
                            break
                if blob:
                    fragments[addr] = blob
                    bytes_ok += len(blob)
                    printed.append("DUMPED       %-20s %-36s 0x%08x (%d B)" %
                                   (fn, sym, addr, len(blob)))
                else:
                    n_dump_fail += 1
                    printed.append("DUMP-FAIL    %-20s %s (%s)" %
                                   (fn, sym, (r.stderr or "").strip()[:80]))
        if bytes_ok == 0 and tier != "HOST":
            printed.append("COMPILED     %-20s (no function sections found)" % fn)
        if tier == "HOST":
            printed.append("COMPILED     %-20s (host tier: no bytes, syntax OK)" % fn)

    # Assemble fragments into baseline symbol spans.  The Ghidra registry
    # groups adjacent functions under one symbol (0x0053fd80 = 112 B covers
    # FUN_0053fd80_a + FUN_0053fd80_b), so a per-symbol bin would be too short.
    written, partial = write_candidate_bins(fragments, base_sizes, cand_dir)
    for addr, covered, size in partial:
        printed.append("PARTIAL      %-20s 0x%08x (%d/%d B covered)" %
                       ("baseline span", addr, covered, size))

    print("\n".join(printed))
    print("recovered files compiled clean: %d / %d" % (n_ok, len(files)))
    if tier == "HOST":
        print("HOST tier: no byte extraction - use --zig or ee-gcc for matching.")
    else:
        print("candidate dir: %s (%d function bins)" % (cand_dir, written))

    if args.fail_on_error:
        if n_fail or n_dump_fail:
            sys.stderr.write("ERROR: %d compile failure(s), %d dump failure(s)\n"
                             % (n_fail, n_dump_fail))
            sys.exit(3)
        if tier == "HOST":
            sys.stderr.write("ERROR: host tier cannot extract bytes; use ee-gcc\n")
            sys.exit(4)
        if written == 0:
            sys.stderr.write("ERROR: no candidate bins produced\n")
            sys.exit(5)

    if not args.no_check:
        print("\n--- match_check ---")
        subprocess.run([sys.executable, os.path.join(TOOLS, "match_check.py"),
                        cand_dir])


if __name__ == "__main__":
    main()
# Crash Nitro Kart Physics

## Summary

Game physics are defined in plain-text CSV files under `common/physics/`. Each character has unique parameters that affect speed, acceleration, handling, and drifting.

## Files

| File | Purpose |
|------|---------|
| `kabase.csv` | Base parameters shared by all karts |
| `kartrepel.csv` | Kart-to-kart repulsion forces (collisions) |
| `kpbase.csv` | Base character parameters |
| `kp<name>.csv` | Per-character parameters |
| `surfparm.csv` | Surface parameters (friction, grip) |

### Characters with individual parameter files

Crash, Coco, Cortex, Crunch, Dingodile, Fake Crash, N. Gin, N. Oxide, N. Trance, N. Tropy, Polar, Pura, Real Velo, Tiny, Zam, Zem.

---

## kabase.csv - Base Parameters

Defines action zones on the base track:

```csv
#LoopPoint, #On, #off, #on, #off, -1, #ActionZones,,
3, 0, 0, 2.5, 2.5, -1, azLeftFire
3, 0, 2.5, 2.5, 2.5, -1, azRightFire
3, 2.56, 1.2, 1.5, 1.5, -1, azStatueA
```

**Format:** `[loop_point], [on_time], [off_time], [zone_width], [zone_height], -1, [zone_name]`

Action zones are track areas that trigger events (for example, fire arrows in Tiki Turbo).

---

## surfparm.csv - Surface Parameters

Defines how each surface behaves:

```csv
#Surface, #Friction, #Grip, #RollResist, #BrakeFactor
asphalt, 0.85, 1.0, 0.02, 1.0
grass, 0.60, 0.7, 0.08, 0.8
sand, 0.50, 0.5, 0.12, 0.6
ice, 0.30, 0.3, 0.01, 0.4
snow, 0.40, 0.4, 0.10, 0.5
mud, 0.35, 0.4, 0.15, 0.5
wood, 0.80, 0.9, 0.03, 0.9
water, 0.55, 0.6, 0.06, 0.7
```

---

## kp<character>.csv - Per-Character Parameters

Each file contains character-specific physics parameters. The exact column names vary by file version; treat the CSV header/comments in the original asset as the source of truth when mapping fields.

| Parameter (typical) | Typical range | Effect |
|---------------------|---------------|--------|
| `MaxSpeed` | 0.8 - 1.2 | Top speed |
| `Acceleration` | 0.7 - 1.3 | Time to reach top speed |
| `TurnRate` | 0.6 - 1.4 | Turn responsiveness |
| `DriftFactor` | 0.5 - 1.5 | Drift behavior |
| `Mass` | 0.8 - 1.5 | Collision resistance |

**Status:** Files identified and readable; parameter mapping is not complete.

## Notes

- Values are normalized relative to base parameters.
- The original game reads these CSVs at load time from the extracted asset pool.
- When modding/repacking, keep formatting and field order consistent with the original file.

See also:
- `docs/01_FORMATS.md` for container formats.
- `docs/04_EXTRACTION.md` for the extraction pipeline.

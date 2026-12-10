# 🧪 SolidWorks smoke test: remove an obvious oversized blank

This example is synthetic and contains no instructor material or private CAD.

## Problem

The source part is a simple rectangular blank. Its native driving dimension is **120 mm**, although the intended envelope only needs **80 mm**. That is a classic, visible DFM problem: unnecessary stock increases material, machining travel, and handling without adding function.

## Native workflow

1. Create the source part in SolidWorks.
2. Save an isolated working copy; leave the source untouched.
3. Read the driving dimension `D1@Sketch1`.
4. Change it from `120 mm` to `80 mm`.
5. Rebuild and save the native part.
6. Export STEP, import it into a new native part, and review the recovered body.

## Evidence from the run

| Check | Result |
| --- | --- |
| Native rebuild | Passed |
| Before envelope | `120 × 80 × 20 mm` |
| After envelope | `80 × 80 × 20 mm` |
| After volume | `128,000 mm³` |
| STEP round trip | One solid body recovered |
| Visual evidence | Isometric, front, top, and right previews generated |

The skill reports this as a verified geometry change, not as proof of strength, tolerance, cycle time, or production cost. Those claims require project-specific evidence.


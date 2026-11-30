# Results: Area vs. Speed

## Variant 1: shared Alzettes (parameter NALZ = 8, 4, 2, 1)

Branch `area/alzette-sharing`, starting from tag `v1-working`.

**Idea.** SPARKLE512 runs 8 Alzettes in parallel each step. With NALZ < 8
Alzettes, a step takes NSUB = 8/NALZ cycles. Each cycle the lowest NALZ
branches go through the Alzettes and the state shifts down by NALZ branches,
so after NSUB cycles all branches are done and back in place; the linear
layer runs in that last cycle. Only `rtl/sparkle512.sv` changes; its ports
stay the same, so the datapath and controller are untouched (they just pass
NALZ down).

**What to expect.**
- Area does not shrink 8x: the 512-bit state register (about 520 FFs), the
  linear layer, the injection logic and the shift/load selectors stay.
  Only the Alzettes (about 254 LUTs each) go away.
- The longest path is still one Alzette plus the linear layer (last cycle
  of each step), so Fmax should stay about the same.
- Cycles per block grow from 10 to 8*NSUB + 2: 18, 34, 66.

**How to run (Grendel).**

    scripts/area_sweep.sh            # all four: 8 4 2 1
    scripts/area_sweep.sh 1          # just one
    PERIOD=10 scripts/area_sweep.sh  # different clock target

Each variant must pass tb_sparkle512, tb_esch384 (custom KAT) and
tb_esch384 (official KAT) before its numbers count. The table is written to
`sim/area_sweep/results.md`; copy it below.

**Power note.** Power is Vivado's vectorless estimate (default switching
activity, no simulation data), so use it only to compare the variants with
each other. Energy per block = dynamic power x clock period x cycles per
block, which does not depend on the clock rate.

### Results (post-route, core only, Vivado 2026.1 defaults, no BRAM/DSP)

AI v1 = branch `own-attempt`. All numbers: `syn/reports/sweep.csv`; full
reports for 15 builds are next to it. Negative WNS = clock missed.

| Design | Part | Period (ns) | WNS (ns) | Fmax (MHz) | LUT | FF | Slice |
|---|---|---|---|---|---|---|---|
| nalz1 | xc7a100tcsg324-1 | 12.5 | -0.155 | 79.02 | 1760 | 537 | 515 |
| nalz1 | xc7a100tcsg324-1 | 13 | 0.371 | 79.18 | 1739 | 537 | 499 |
| nalz1 | xc7a100tcsg324-1 | 14 | 0.582 | 74.53 | 1718 | 537 | 489 |
| nalz1 | xc7a100tcsg324-1 | 15 | 0.264 | 67.86 | 1716 | 537 | 499 |
| nalz1 | xc7vx485tffg1761-2 | 6.5 | 0.126 | 156.89 | 1772 | 537 | 517 |
| nalz1 | xc7vx485tffg1761-2 | 7 | 0.489 | 153.59 | 1771 | 537 | 520 |
| nalz1 | xc7vx485tffg1761-2 | 7.5 | 0.552 | 143.93 | 1723 | 537 | 517 |
| nalz1 | xc7vx485tffg1761-2 | 10 | 1.665 | 119.98 | 1708 | 537 | 487 |
| nalz2 | xc7a100tcsg324-1 | 12.5 | 0.106 | 80.68 | 1934 | 533 | 517 |
| nalz2 | xc7a100tcsg324-1 | 13 | 0.103 | 77.54 | 1874 | 533 | 531 |
| nalz2 | xc7a100tcsg324-1 | 14 | 0.620 | 74.74 | 1887 | 533 | 537 |
| nalz2 | xc7a100tcsg324-1 | 15 | 0.146 | 67.32 | 1837 | 533 | 509 |
| nalz2 | xc7vx485tffg1761-2 | 6.5 | -0.033 | 153.07 | 1962 | 533 | 566 |
| nalz2 | xc7vx485tffg1761-2 | 7 | 0.200 | 147.06 | 1919 | 533 | 553 |
| nalz2 | xc7vx485tffg1761-2 | 7.5 | 0.318 | 139.24 | 1919 | 533 | 542 |
| nalz2 | xc7vx485tffg1761-2 | 10 | 1.918 | 123.73 | 1825 | 533 | 516 |
| nalz4 | xc7a100tcsg324-1 | 12.5 | -0.497 | 76.94 | 2035 | 532 | 540 |
| nalz4 | xc7a100tcsg324-1 | 13 | -0.350 | 74.91 | 2015 | 532 | 541 |
| nalz4 | xc7a100tcsg324-1 | 14 | -0.333 | 69.77 | 1991 | 532 | 535 |
| nalz4 | xc7a100tcsg324-1 | 15 | 0.165 | 67.41 | 2001 | 532 | 541 |
| nalz4 | xc7vx485tffg1761-2 | 6.5 | -0.240 | 148.37 | 2084 | 532 | 563 |
| nalz4 | xc7vx485tffg1761-2 | 7 | -0.228 | 138.35 | 2024 | 532 | 548 |
| nalz4 | xc7vx485tffg1761-2 | 7.5 | 0.087 | 134.90 | 2024 | 532 | 551 |
| nalz4 | xc7vx485tffg1761-2 | 10 | 1.316 | 115.15 | 1980 | 532 | 534 |
| nalz8 | xc7a100tcsg324-1 | 12.5 | -0.756 | 75.44 | 2450 | 537 | 644 |
| nalz8 | xc7a100tcsg324-1 | 13 | -0.429 | 74.47 | 2446 | 537 | 654 |
| nalz8 | xc7a100tcsg324-1 | 14 | 0.263 | 72.80 | 2443 | 537 | 643 |
| nalz8 | xc7a100tcsg324-1 | 15 | 0.335 | 68.19 | 2443 | 537 | 648 |
| nalz8 | xc7vx485tffg1761-2 | 6.5 | -1.699 | 121.97 | 2465 | 537 | 683 |
| nalz8 | xc7vx485tffg1761-2 | 7 | -0.260 | 137.74 | 2452 | 537 | 682 |
| nalz8 | xc7vx485tffg1761-2 | 7.5 | -0.625 | 123.08 | 2458 | 537 | 692 |
| nalz8 | xc7vx485tffg1761-2 | 10 | 1.276 | 114.63 | 2445 | 537 | 637 |
| ai_v1 | xc7a100tcsg324-1 | 12.5 | -0.901 | 74.62 | 2061 | 522 | 548 |
| ai_v1 | xc7a100tcsg324-1 | 13 | -0.321 | 75.07 | 2041 | 522 | 561 |
| ai_v1 | xc7a100tcsg324-1 | 14 | 0.219 | 72.56 | 2030 | 522 | 534 |
| ai_v1 | xc7a100tcsg324-1 | 15 | 0.470 | 68.82 | 2038 | 522 | 545 |
| ai_v1 | xc7vx485tffg1761-2 | 6.5 | -0.554 | 141.76 | 2078 | 522 | 555 |
| ai_v1 | xc7vx485tffg1761-2 | 7 | -0.149 | 139.88 | 2057 | 522 | 556 |
| ai_v1 | xc7vx485tffg1761-2 | 7.5 | 0.061 | 134.43 | 2046 | 522 | 545 |
| ai_v1 | xc7vx485tffg1761-2 | 10 | 1.032 | 111.51 | 2030 | 522 | 549 |

Cycles for n blocks: AI v1 9n+22; NALZ=8/4/2/1: 10n+24, 18n+44, 34n+84, 66n+164.
Comparison with prior work: see docs/report/main.pdf.

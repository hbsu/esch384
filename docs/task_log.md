# Task Log

| Task | Owner | Status | Test result | Date |
|------|-------|--------|-------------|------|
| Phase 1: setup (env, course notes, repo) | Henry Su | Done | env.sh loads Vivado/xsim 2026.1 | 2026-11-09 |
| Phase 2: spec + official code downloaded into repo | Henry Su | Done | spec PDF identical to copy inside NIST zip | 2026-11-09 |
| Phase 2: reference model (official C + esch_tool) | Henry Su | Done | official code reproduces all 1025 official KATs | 2026-11-09 |
| Phase 2: custom KATs, unit vectors, debug trace | Henry Su | Done | `make check` in ref/: 5/5 PASS | 2026-11-09 |
| Phase 2: slides 1-3, 8, 11 | Henry Su | Done | deck builds, no shapes off-page | 2026-11-09 |
| P3 task 1: Alzette ARX-box (rtl/alzette.sv, combinational) + tb_alzette | Henry Su | Done | 64/64 vectors pass; mutated copy fails 64/64 | 2026-11-09 |
| Synthesis check script (scripts/check_synth.sh, syn/part.tcl) | Henry Su | Done | alzette: 254 LUTs, 0 latches; latch test module correctly FAILS | 2026-11-09 |
| P3 task 2: linear layer L8 (rtl/sparkle_linear.sv) + tb_sparkle_linear | Henry Su | Done | 64/64 pass; 2 mutated copies fail; synth OK, 320 LUTs | 2026-11-09 |
| P3 task 3: SPARKLE512 (rtl/sparkle_step.sv, rtl/sparkle512.sv) + tb_sparkle512 | Henry Su | Done | 71/71 (64 vectors + busy/reset/back-to-back); 2 mutations fail; synth 2023 LUTs, 521 FFs. Note: xsim crashes on string ternaries passed to tasks, use a variable | 2026-11-09 |
| P3 task 6: top level (rtl/esch384.sv) + full KAT tb_esch384 | Nick Ngo | Done | 1025/1025 official KATs, 34/34 custom, cycle + handshake checks; 4 mutated copies fail; trace matches ref; synth 2604 LUTs, 530 FFs | 2026-11-18 |
| P4 variant 1: shared Alzettes, NALZ = 8/4/2/1 (branch area/alzette-sharing) | Nick Ngo | Done | all four: 71/71, 1025/1025, 34/34 (run 2026-11-29); 6 broken NALZ=1 copies fail | 2026-11-19 |
| P3 task 7: place and route with saved reports (syn/run_syn.tcl, scripts/run_syn.sh) | Henry Su | Done | NALZ=1: 1716 LUTs, 15 ns met, 0 routing errors (core only) | 2026-11-29 |
| Final report, results slide, submission package | Henry Su | Done | docs/report/, slides/esch384_results.pptx | 2026-11-29 |

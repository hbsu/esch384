# AI Tool Log

| Date | Tool | Files | What it did |
|------|------|-------|-------------|
| 2026-11-09 | Claude Code (Claude Opus 5.5) | .gitignore, README.md, scripts/env.sh, docs/*.md | Phase 1 setup: environment check, course notes, repo layout |
| 2026-11-09 | Claude Code (Claude Opus 5.5) | ref/esch_tool.c, ref/Makefile, ref/check_vectors.py, ref/include/crypto_hash.h, ref/README.md, ref/kat/, ref/vectors/, scripts/compare_kat.py, docs/architecture.md, slides/build_slides.py | Phase 2: downloaded spec and official code, wrote reference wrapper, debug trace, KATs, vectors, parameter table, first slides |
| 2026-11-09 | Claude Code sub-agent (Claude Opus 5.5) | rtl/alzette.sv, tb/tb_alzette.sv, scripts/run_sim.sh | Phase 3 task 1: Alzette RTL, self-checking testbench, sim script. Reviewed and re-tested by lead agent |
| 2026-11-09 | Claude Code (Claude Opus 5.5) | scripts/check_synth.sh, syn/part.tcl, syn/check_synth.tcl | Synthesizability check (Vivado out-of-context synth; fails on errors, critical warnings, latches) |
| 2026-11-09 | Claude Code sub-agent (Claude Opus 5.5) | rtl/sparkle_linear.sv, tb/tb_sparkle_linear.sv | Phase 3 task 2: linear layer RTL + testbench. Reviewed and re-tested by lead agent |
| 2026-11-09 | Claude Code sub-agent (Claude Opus 5.5) | rtl/sparkle_step.sv, rtl/sparkle512.sv, tb/tb_sparkle512.sv | Phase 3 task 3: one-step-per-cycle permutation + testbench. Reviewed and re-tested by lead agent |
| 2026-11-09 | Claude Code (Claude Opus 5.5) | docs/rtl_workflow.md | Step-by-step RTL workflow and task 4-6 specs for Nick |
| 2026-11-10 | Claude Code (Claude Opus 5.5) | docs/design_doc/design_doc.tex, design_doc.pdf | Phase 2 course deliverable: 1-page design document |
| 2026-11-10 | Claude Code (Claude Opus 5.5) | slides/make_progress_slide.py, slides/esch384_progress.pptx | One-slide progress report for 11/11 lecture |
| 2026-11-10 | Claude Code (Claude Opus 5.5) | slides/pptx_to_pdf.py, slides/esch384_progress.pdf | PDF version of the progress slide (no LibreOffice on Grendel) |
| 2026-11-18 | Claude Code (Claude Opus 5.5) | rtl/esch_inject.sv, rtl/esch384_datapath.sv, rtl/esch384_ctrl.sv | Nick wrote the RTL; Claude explained the spec, suggested the module split and ports, reviewed each file, gave code snippets (padding loop, l(), ConstM, FSM skeleton), and fixed syntax in esch384_ctrl.sv plus two bugs in esch384_datapath.sv |
| 2026-11-18 | Claude Code (Claude Opus 5.5) | rtl/esch384.sv, tb/tb_esch384.sv, docs/architecture.md section 3 | Phase 3 task 6: top-level wiring, KAT-driven testbench (digest, cycle count, handshake, TRACE debug output), mutation testing, architecture write-up |
| 2026-11-19 | Claude Code (Claude Opus 5.5) | rtl/sparkle512.sv, rtl/esch384_datapath.sv, rtl/esch384.sv, tb/tb_sparkle512.sv, tb/tb_esch384.sv, scripts/run_sim.sh, scripts/area_sweep.sh, syn/fmax_ooc.tcl, docs/results.md | Phase 4 variant 1: NALZ parameter (8/4/2/1 shared Alzettes), testbenches parameterized, sweep script (tests + place-and-route + power). Scheme checked with a Perl cycle model against the permutation vectors (256/256; mutated model fails) |
| 2026-11-29 | Claude Code (Claude Opus 5.5) | syn/run_syn.tcl, scripts/run_syn.sh, scripts/make_submission.sh, syn/reports/, docs/report/, docs/results.md, slides/make_results_slide.py, slides/esch384_results.pptx | Full re-test, final builds, report, results slide, packaging |

Effort setting: medium (reported by the team).
Correction 2026-11-29: the 2026-11-18 task 6 row and the trailer of commit
955d745 said "Opus 5"; per Nick this was a typo for Opus 5.5.

## Notable prompts
- "Begin Phase 1" (from CLAUDE.md): environment check, course notes,
  repo layout, first commit.
- "Start phase 2" and "Any documentation you find make sure to download/include it into the repo".
- "Lets just create the final report, slide, and put it all together with the code."
- Note: ref/official/ is unmodified third-party code (SPARKLE team, GPLv3), not AI-generated.

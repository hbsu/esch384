# Esch384 on FPGA

Hardware implementation of **Esch384**, the 384-bit hash from the
SPARKLE family (NIST Lightweight Cryptography finalist).
NCSU ECE 545 course project. Team: Henry Su, Nick Ngo.

**Working on RTL? Start with [docs/rtl_workflow.md](docs/rtl_workflow.md).**

## Layout
    docs/      course notes, architecture, task log, AI log, diagrams
    ref/       reference model + known-answer tests (KATs)
    rtl/       synthesizable SystemVerilog
    tb/        testbenches
    sim/       simulation outputs (not in git)
    syn/       Vivado scripts, constraints, reports
    slides/    slide generator script + .pptx
    scripts/   env.sh, run_sim.sh, run_syn.sh, compare_kat.py

## Setup (NCSU Grendel)
    python3 -m venv .venv && .venv/bin/pip install python-pptx graphviz matplotlib
    source scripts/env.sh        # loads Vivado/xsim 2026.1 + venv

## Reference model
    cd ref && make check         # builds the C model, runs all reference checks
See ref/README.md. Spec PDF: docs/spec/sparkle-spec-final.pdf.

## Slides
    python slides/build_slides.py   # after sourcing scripts/env.sh

## Simulate
    scripts/run_sim.sh tb_alzette   # prints TEST PASSED/FAILED, exit 0 on pass

## Check that a module synthesizes cleanly
    scripts/check_synth.sh alzette  # fails on errors, critical warnings, latches

## Full KAT test (final design: one Alzette)
    NALZ=1 scripts/run_sim.sh tb_esch384                                          # our 34
    NALZ=1 scripts/run_sim.sh tb_esch384 KAT=$PWD/ref/official/LWC_HASH_KAT_384.txt   # official 1025
    scripts/area_sweep.sh        # everything for NALZ = 8, 4, 2, 1

## Place and route
    scripts/run_syn.sh [nalz] [period_ns] [part]   # default: 1, 15, syn/part.tcl
Reports go to syn/reports/. The core is built without I/O pins (268 bits > 210 pins).

## Report and slide
    docs/report/main.pdf, slides/esch384_results.pptx
    scripts/make_submission.sh   # collects everything into submission/

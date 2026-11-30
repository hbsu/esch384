"""Fills the course results template (one slide).
Run: .venv/bin/python slides/make_results_slide.py [template.pptx]
Output: slides/esch384_results.pptx. Numbers come from syn/reports/.
"""
import copy, sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Pt
ROOT = Path(__file__).resolve().parent.parent
tpl = sys.argv[1] if len(sys.argv) > 1 else ROOT / "ECE_545_Final_Project_Results_v2.pptx"
prs = Presentation(tpl)
s = prs.slides[0]
sh = {x.shape_id: x for x in s.shapes}
N, E = " ", " "

def line(i, p, rest, label=True):
    """Keep the bold label run; put the rest in the next run, drop the others."""
    runs = sh[i].text_frame.paragraphs[p].runs
    k = 1 if label else 0
    runs[k].text = rest
    for r in runs[k + 1:]:
        r._r.getparent().remove(r._r)

line(3, 0, "Team [#]: Esch384 (Hash)", False)
line(4, 0, "Henry Su · Nick Ngo", False)
line(5, 0, f" □{N}max{N}speed{E}■{N}min{N}area")
line(9, 0, f" □{N}bit-serial{E}□{N}byte-serial")
line(9, 1, f"■{N}64-bit{N}serial{E}□{N}round-serial", False)
line(9, 2, f"□{N}2-round{N}unrolled{E}□{N}N/A-round{N}unrolled", False)
line(10, 0, f" 1{E}Cycles/round: 8")
line(11, 0, " rotating state shares 1 Alzette; linear layer merged into its last cycle")
line(12, 0, f" ■{N}RTL{N}(SystemVerilog){E}□{N}HLS")
line(13, 0, f" □{N}LWC{N}HW{N}API{E}■{N}core{N}only{E}□{N}custom")
line(16, 0, " Claude Opus 5.5 (RTL, TB, debug)")
line(17, 0, " medium")
line(18, 0, f" □{N}chat{E}■{N}coding{N}agent{E}□{N}IDE{N}plug-in")
line(19, 0, " ~28 prompts (Henry), 5 iterations, [__] h")
line(20, 0, " Nick wrote inject, datapath, FSM")
line(21, 0, " one Alzette reused 8 times per step while the state rotates; 1716 vs. 2038 LUTs (−15.8%), 7.4× cycles")
line(24, 0, f" Vivado{N}2026.1{E}HLS{N}n/a")
line(25, 0, f" ■{N}none{E}□{N}synth:{N}N/A")
line(25, 1, f"□{N}impl:{N}N/A{E}□{N}other:{N}N/A", False)
line(26, 0, f" 1025/1025 KATs  ■{N}self-checking{N}TB")
line(26, 1, f"■{N}compiles error-free  □{N}works on an actual FPGA", False)
line(27, 0, f" ■{N}none")
line(27, 1, f"□{N}masking,{N}order{N}N/A{E}□{N}hiding{E}□{N}other", False)
line(39, 0, " untested")
line(28, 0, f" ■{N}none{E}□{N}yes")

rows = [
 ["This work (final)", "xc7a100t-1", "64b serial", "none", "1716", "537", "499", "0", "0", "67.86", "296", "131.6", "0.077"],
 ["This work (AI v1)", "xc7a100t-1", "512b round", "none", "2038", "522", "545", "0", "0", "68.82", "40", "978.8", "0.480"],
 ["Final, on Virtex-7", "xc7vx485t-2", "64b serial", "none", "1723", "537", "517", "0", "0", "143.93", "296", "279.1", "0.162"],
 ["2 Alzettes, Virtex-7", "xc7vx485t-2", "128b serial", "none", "1919", "533", "542", "0", "0", "139.24", "152", "524.2", "0.273"],
 ["[1] serial (area)", "Virtex-7*", "1 ARX-box", "NR", "1762*", "NR", "NR", "NR", "NR", "188.60", "367*", "131.61*", "0.075*"],
 ["[1] hybrid (balance)", "Virtex-7*", "shared ARX", "NR", "1931*", "NR", "NR", "NR", "NR", "184.19", "223*", "211.57*", "0.110*"],
 ["[1] parallel (speed)", "Virtex-7*", "512b round", "NR", "2665*", "NR", "NR", "NR", "NR", "144.42", "43*", "861.95*", "0.323*"],
]
t = sh[36].table
tbl = t._tbl
trs = tbl.tr_lst
for k in range(2):                      # two extra rows, styled like the prior-work rows
    trs[3].addnext(copy.deepcopy(trs[3]))
for r, vals in enumerate(rows, start=1):
    for c, v in enumerate(vals):
        p = t.cell(r, c).text_frame.paragraphs[0]
        if p.runs:
            p.runs[0].text = v
            for extra in p.runs[1:]:
                extra._r.getparent().remove(extra._r)
        else:
            epr = p._p.find("{http://schemas.openxmlformats.org/drawingml/2006/main}endParaRPr")
            run = p.add_run(); run.text = v
            run.font.size = Pt(12); run.font.name = "Arial"
        p.runs[0].font.bold = bool(r == 1 or c == 0 and r <= 2)
for tr in list(tbl.tr_lst)[1:]:
    tr.h = 274320
sh[36].height = sum(tr.h for tr in tbl.tr_lst)
# use the first column's and part column's width where the text needs it
w = [1930000, 1130000, 1080000, 560000, 640000, 560000, 560000, 640000, 560000, 850000, 900000, 950000, 906715]
for col, v in zip(t.columns, w):
    col.width = v
for i, k in ((32, 4), (33, 4), (34, 9), (35, 9)):   # group headings follow the columns
    sh[i].left = sh[36].left + sum(w[:k]) + (0 if i in (33, 35) else 70000)
bottom = sh[36].top + sh[36].height
line(37, 0, f" message 32 · associated data N/A · digest 48{E}|{E}TP at Fmax, long messages (absorb), post-place-and-route; clocks met: 15 / 7.5 ns")
line(38, 0, " [1] Khan et al., IEEE IoT J. 2023; *part/stage not stated; TP = 256 bits over whole hash (ours same way: 124.5, 234.5 Mbps)")
sh[37].top = bottom + 20000
sh[38].top = sh[37].top + 205000

n = s.notes_slide.notes_text_frame
n.text = n.text + """

--- TEAM NOTES ---
Final design: NALZ=1 (one Alzette). AI v1: branch own-attempt, the complete AI-generated design (one step per cycle), built on the same part, tool and 15 ns clock.
All builds: Vivado 2026.1 defaults, out-of-context (core only, no I/O wrapper), zero routing errors, timing met: 15 ns on xc7a100tcsg324-1, 7.5 ns on xc7vx485tffg1761-2. KATs: 1025/1025 official and 34/34 of our own for all NALZ values. Not run: gate-level simulation, board.
Latency: first block accepted to D2 accepted, 32-byte message, no stalls. NALZ=1: 66n+164 cycles. AI v1: 9n+22. Long-message absorb throughput: 128*Fmax/66 (NALZ=1), 128*Fmax/34 (NALZ=2), 128*Fmax/9 (AI v1). Time per hash on Virtex-7: ours 2.057 us vs. serialized 1.945 us.
Prior work metric: Khan latencies fit 36 steps (36k+c), i.e. a two-block message, and their Mbps = 256*f/cycles over the whole hash. Message length is our inference. The same formula for ours on Virtex-7: final 124.5 Mbps (5.4% below serialized, 2.2% fewer LUTs, 19.3% fewer cycles); 2 Alzettes 234.5 Mbps (10.8% above hybrid, 0.6% fewer LUTs).  At a 7 ns clock the final design is 1771 LUTs, 0.5% above the serialized core, so the area win depends on the clock target. They do not state part, speed grade or whether LUTs are post-route.
AI v1 on Virtex-7, 7.5 ns: 2046 LUTs, 860.4 Mbps by the same formula, vs. parallelized 2665 LUTs, 861.95 Mbps.
Searched: web search for Esch384/Esch256/SPARKLE FPGA, and the 2025 ACM Computing Surveys review (doi 10.1145/3721122), which lists only Khan et al. for Esch384. Not exhaustive.
Datapath: the state register is 512 bits; 64 bits (one branch) pass through the Alzette per cycle. Human work: Nick wrote the injection, datapath and FSM RTL; AI fixed two bugs in the datapath and syntax in the FSM."""
prs.save(ROOT / "slides" / "esch384_results.pptx")

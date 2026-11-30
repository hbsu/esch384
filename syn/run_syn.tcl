# Core-only (out-of-context) place and route with saved reports.
# The core has 268 I/O bits, more than the 210 pins of the csg324 package, so
# it is built without I/O buffers or pins.
# Usage: vivado -mode batch -source syn/run_syn.tcl
#          -tclargs <rtl_dir> <part> <period_ns> <nalz|none> <out_dir>
# Vivado default synthesis and implementation settings.
set rtl    [lindex $argv 0]
set part   [lindex $argv 1]
set period [lindex $argv 2]
set nalz   [lindex $argv 3]
set out    [lindex $argv 4]
file mkdir $out
read_verilog -sv [glob $rtl/*.sv]
if {$nalz eq "none"} {
    synth_design -top esch384 -part $part -mode out_of_context
} else {
    synth_design -top esch384 -part $part -mode out_of_context -generic NALZ=$nalz
}
create_clock -name clk -period $period [get_ports clk]
opt_design
place_design
route_design
report_utilization    -file $out/utilization.rpt
report_timing_summary -file $out/timing.rpt
report_route_status   -file $out/route_status.rpt
report_drc            -file $out/drc.rpt
set wns [get_property SLACK [get_timing_paths -max_paths 1 -setup]]
set whs [get_property SLACK [get_timing_paths -max_paths 1 -hold]]
set util [report_utilization -return_string]
foreach {name pat} {luts {Slice LUTs\*?} ffs {Slice Registers} slices {Slice} bram {Block RAM Tile} dsp {DSPs}} {
    set v NA
    regexp "\\|\\s*$pat\\s*\\|\\s*(\[0-9.\]+)" $util -> v
    set $name $v
}
# Extra check: paths from input ports / to output ports. They are not
# constrained above; here they are timed as if registers sat right outside.
set_input_delay  -clock clk 0 [get_ports -filter {DIRECTION == IN && NAME != clk}]
set_output_delay -clock clk 0 [get_ports -filter {DIRECTION == OUT}]
set wns_io [get_property SLACK [get_timing_paths -max_paths 1 -setup]]
report_timing_summary -file $out/timing_with_io.rpt
puts "RESULT part=$part nalz=$nalz period=$period wns=$wns whs=$whs fmax=[format %.2f [expr {1000.0/($period-$wns)}]] luts=$luts ffs=$ffs slices=$slices bram=$bram dsp=$dsp wns_with_io=$wns_io"

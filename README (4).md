# Task 04 - Document Timing and Results (VLSI Design Internship)
All data is synthetic (fictional practice case). No credentials or personal data. Simulation only, no physical signoff.

## Files (repository root)
- simulation_report.pdf - DELIVERABLE: simulation report (waveforms, timing assumptions, results, validation, limitations)
- practice-data.csv, data-dictionary.csv - original inputs (unchanged)
- working-copy.csv - separate working copy of the input
- logic_module.v - design under test (from Task 02)
- testbench.v - testbench (from Task 03, with $dumpfile/$dumpvars added to write the waveform)
- validate_model.py - Python reference model; rebuilds the event timeline and result files
- waveform_table.csv - timeline of every applied case: apply time, compare time, inputs, expected, observed
- validation_results.csv - 3 validation cases (V01 normal, V02 missing input, V03 constraint violation)
- test_log.txt - log from validate_model.py
- simulation-evidence.jpg - screenshot of the simulator log (EDA Playground, Icarus Verilog)
- waveform_evidence.pdf - EPWave waveform screenshot

## Workflow (original -> output)
practice-data.csv -> working-copy.csv -> testbench.v + logic_module.v (EDA Playground) -> simulator log + EPWave waveform -> simulation_report.pdf
practice-data.csv -> validate_model.py -> waveform_table.csv + validation_results.csv + test_log.txt

## Timing assumptions (summary)
- Zero-delay, combinational RTL simulation; no clock, setup/hold or propagation delay is modelled.
- Case i is applied at t = i and compared at t = i + 1; V01 at t = 16, V02 at t = 17; $finish at t = 18. The time unit is abstract (no `timescale directive).
- No synthesis, static timing analysis or physical signoff was performed; no timing or silicon claims are made.
- Missing (x) inputs are never silently replaced; out-of-range values are rejected.

## Results
Simulator log: 16 practice cases, 0 errors; V01, V02 and V03 PASS (see simulation-evidence.jpg). Details and waveform in simulation_report.pdf.

## How to reproduce
1. edaplayground.com -> Icarus Verilog; logic_module.v in the design pane, testbench.v in the testbench pane; tick "Open EPWave after run"; Run.
2. `python3 validate_model.py` regenerates waveform_table.csv, validation_results.csv and test_log.txt.

## Limitations
- Zero-delay combinational model only; no real timing, glitch or physical effects.
- CSV result files come from a Python reference model of the same equation; the simulator log and waveform are the primary evidence.

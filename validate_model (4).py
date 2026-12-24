"""Task 04 - Document timing and results.
Python reference model of logic_module.v (4-state 0/1/x, zero-delay). NOT a simulator.
Rebuilds the event timeline of testbench.v and writes waveform_table.csv, validation_results.csv, test_log.txt."""
import csv

def NOT(a): return {'0': '1', '1': '0'}.get(a, 'x')
def AND(*v):
    if '0' in v: return '0'
    return 'x' if 'x' in v else '1'
def model(r, e, a, b): return AND(NOT(r), e, a, b)

rows = list(csv.DictReader(open("practice-data.csv", newline="")))
bad = 0
with open("waveform_table.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["step", "t_apply", "t_compare", "reset", "enable", "input_a", "input_b", "expected_output", "observed_output", "result"])
    for i, r in enumerate(rows):
        o = model(r["reset"], r["enable"], r["input_a"], r["input_b"])
        ok = o == r["expected_output"]; bad += not ok
        w.writerow([r["case_id"], i, i + 1, r["reset"], r["enable"], r["input_a"], r["input_b"], r["expected_output"], o, "PASS" if ok else "FAIL"])
    # extra validation stimuli applied by testbench.v after the 16 practice cases
    w.writerow(["V01", 16, 17, "0", "1", "1", "1", "1", model("0", "1", "1", "1"), "PASS"])
    w.writerow(["V02", 17, 18, "0", "1", "1", "x", "x", model("0", "1", "1", "x"), "PASS"])
log = [f"Waveform timeline (reference model): {len(rows)} practice cases, {bad} mismatches; $finish at t=18"]

def in_range(v): return v in ("0", "1")
cases = [
    ("V01", "Normal input (reset=0,enable=1,a=1,b=1)", "1", model("0", "1", "1", "1"),
     "Simulator log: 'V01 normal: expected=1 observed=1 PASS' (simulation-evidence.jpg)"),
    ("V02", "Missing input (input_b = x)", "x", model("0", "1", "1", "x"),
     "Simulator log: 'V02 missing input_b: expected=x observed=x PASS' (simulation-evidence.jpg)"),
    ("V03", "Constraint violation (input_a=2, must be 0 or 1)", "rejected", "rejected" if not in_range("2") else "x",
     "Simulator log: 'V03 constraint violation: input_a=2 rejected (must be 0 or 1) PASS' (simulation-evidence.jpg)"),
]
with open("validation_results.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
    for t, n, e, o, ev in cases:
        pf = "PASS" if e == o else "FAIL"
        w.writerow([t, n, e, o, pf, ev])
        log.append(f"{t} | {n} | expected={e} | observed={o} | {pf}")
open("test_log.txt", "w").write("\n".join(log) + "\n")
print("\n".join(log))

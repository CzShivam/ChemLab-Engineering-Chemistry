# Practical Report — Experiment 01

**Title:** Water Analysis and Hardness Calculation  
**Course:** BT-101 Engineering Chemistry, Semester I

## Problem statement
Water Analysis and Hardness Calculation: write and execute a Python program to perform the calculation or classification specified in the assignment.

## Chemistry concept
EDTA titration estimates Ca2+ and Mg2+ hardness. The assignment specifies hardness (mg/L as CaCO3) = V × M × 100000 / S, where V is EDTA volume in mL, M is EDTA molarity and S is sample volume in mL.

## Algorithm
1. Read EDTA volume, EDTA molarity and sample volume. 2. Validate positive values. 3. Apply the assignment formula. 4. Classify hardness using common descriptive bands: 0–60 soft, 61–120 moderately hard, 121–180 hard, above 180 very hard. 5. If temporary and permanent hardness are supplied, calculate their percentage contributions.

## Source code
See [`main.py`](main.py).

## Test cases and outputs
- Input `10,0.01,50` → Expected output: 200.00 mg/L as CaCO3 · Very hard
- Input `5,0.01,100` → Expected output: 50.00 mg/L as CaCO3 · Soft
- Input `6,0.01,50` → Expected output: 120.00 mg/L as CaCO3 · Moderately hard

## Conclusion
The program estimates total hardness as CaCO3 and helps interpret water quality for domestic and industrial use.

> Note: Run the program and record the actual terminal output before submission. Expected outputs are included as test references.

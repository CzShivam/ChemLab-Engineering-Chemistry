# Experiment 01: Water Analysis and Hardness Calculation

## Objective
Implement the programming assignment using Python.

## Chemistry concept
EDTA titration estimates Ca2+ and Mg2+ hardness. The assignment specifies hardness (mg/L as CaCO3) = V × M × 100000 / S, where V is EDTA volume in mL, M is EDTA molarity and S is sample volume in mL.

## Algorithm
1. Read EDTA volume, EDTA molarity and sample volume. 2. Validate positive values. 3. Apply the assignment formula. 4. Classify hardness using common descriptive bands: 0–60 soft, 61–120 moderately hard, 121–180 hard, above 180 very hard. 5. If temporary and permanent hardness are supplied, calculate their percentage contributions.

## Test cases
| Test input | Expected result |
|---|---|
| `10,0.01,50` | 200.00 mg/L as CaCO3 · Very hard |
| `5,0.01,100` | 50.00 mg/L as CaCO3 · Soft |
| `6,0.01,50` | 120.00 mg/L as CaCO3 · Moderately hard |

## Conclusion
The program estimates total hardness as CaCO3 and helps interpret water quality for domestic and industrial use.

## Execution
```bash
python main.py
```

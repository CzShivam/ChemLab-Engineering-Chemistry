# Experiment 08: IR Functional Group Identification

## Objective
Implement the programming assignment using Python.

## Chemistry concept
Infrared spectroscopy measures absorption associated with molecular vibrations. The assignment's sample reference points include C=O near 1700 cm-1, O-H at 3200–3600 cm-1 and C-H at 2850–3000 cm-1.

## Algorithm
1. Read IR peak wavenumber in cm-1. 2. Validate positive value. 3. Compare with the assignment ranges. 4. Display the probable functional group or report no match. 5. For multiple peaks, repeat the lookup for each peak.

## Test cases
| Test input | Expected result |
|---|---|
| `1700` | C=O |
| `3400` | O-H |
| `2920` | C-H |

## Conclusion
The program gives a preliminary functional-group clue from IR peak positions; complete identification requires the full spectrum and context.

## Execution
```bash
python main.py
```

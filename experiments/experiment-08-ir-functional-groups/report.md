# Practical Report — Experiment 08

**Title:** IR Functional Group Identification  
**Course:** BT-101 Engineering Chemistry, Semester I

## Problem statement
IR Functional Group Identification: write and execute a Python program to perform the calculation or classification specified in the assignment.

## Chemistry concept
Infrared spectroscopy measures absorption associated with molecular vibrations. The assignment's sample reference points include C=O near 1700 cm-1, O-H at 3200–3600 cm-1 and C-H at 2850–3000 cm-1.

## Algorithm
1. Read IR peak wavenumber in cm-1. 2. Validate positive value. 3. Compare with the assignment ranges. 4. Display the probable functional group or report no match. 5. For multiple peaks, repeat the lookup for each peak.

## Source code
See [`main.py`](main.py).

## Test cases and outputs
- Input `1700` → Expected output: C=O
- Input `3400` → Expected output: O-H
- Input `2920` → Expected output: C-H

## Conclusion
The program gives a preliminary functional-group clue from IR peak positions; complete identification requires the full spectrum and context.

> Note: Run the program and record the actual terminal output before submission. Expected outputs are included as test references.

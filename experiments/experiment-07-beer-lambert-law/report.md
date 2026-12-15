# Practical Report — Experiment 07

**Title:** Beer-Lambert Law Calculator  
**Course:** BT-101 Engineering Chemistry, Semester I

## Problem statement
Beer-Lambert Law Calculator: write and execute a Python program to perform the calculation or classification specified in the assignment.

## Chemistry concept
Beer-Lambert law states A = εcl, where A is absorbance, ε is molar absorptivity, c is concentration and l is optical path length.

## Algorithm
1. Read absorbance, molar absorptivity and path length. 2. Validate ε and l as positive. 3. Calculate c = A/(εl). 4. Display concentration in mol/L.

## Source code
See [`main.py`](main.py).

## Test cases and outputs
- Input `0.5,1000,1` → Expected output: 0.0005 mol/L
- Input `1.0,2000,1` → Expected output: 0.0005 mol/L
- Input `0.2,500,2` → Expected output: 0.0002 mol/L

## Conclusion
The program calculates unknown concentration from absorbance and is used in quantitative UV-visible spectroscopy.

> Note: Run the program and record the actual terminal output before submission. Expected outputs are included as test references.

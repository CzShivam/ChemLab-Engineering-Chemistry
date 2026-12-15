# Practical Report — Experiment 02

**Title:** Boiler Water Treatment and Softening  
**Course:** BT-101 Engineering Chemistry, Semester I

## Problem statement
Boiler Water Treatment and Softening: write and execute a Python program to perform the calculation or classification specified in the assignment.

## Chemistry concept
The lime-soda process uses calcium hydroxide (lime) and sodium carbonate (soda ash) to precipitate calcium and magnesium hardness. Exact stoichiometry depends on the chemical species and alkalinity.

## Algorithm
1. Read treatment volume and calcium/magnesium hardness as CaCO3. 2. Validate values. 3. For this simplified educational estimate, calculate lime equivalent as 0.74 × magnesium hardness and soda equivalent as 1.06 × calcium hardness, multiplied by water volume in litres. 4. Display method summaries and assumptions.

## Source code
See [`main.py`](main.py).

## Test cases and outputs
- Input `1000,100,50` → Expected output: Lime 37000 mg; soda 106000 mg (simplified)
- Input `500,0,80` → Expected output: Lime 29600 mg; soda 0 mg (simplified)
- Input `100,25,25` → Expected output: Lime 1850 mg; soda 2650 mg (simplified)

## Conclusion
The program introduces theoretical softening chemical estimates and compares lime-soda, zeolite and ion-exchange processes. Full plant dosing needs complete analysis.

> Note: Run the program and record the actual terminal output before submission. Expected outputs are included as test references.

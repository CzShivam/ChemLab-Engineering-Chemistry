# Practical Report — Experiment 03

**Title:** Lubricants and Their Properties  
**Course:** BT-101 Engineering Chemistry, Semester I

## Problem statement
Lubricants and Their Properties: write and execute a Python program to perform the calculation or classification specified in the assignment.

## Chemistry concept
Kinematic viscosity indicates resistance to flow. The viscosity ratio compares values at 40°C and 100°C. A standards-based viscosity index (VI) requires ASTM D2270 reference values.

## Algorithm
1. Read kinematic viscosities at 40°C and 100°C. 2. Validate positive values. 3. Calculate the ratio ν40/ν100. 4. Read flash/fire, cloud/pour points. 5. Check whether fire point exceeds flash point. 6. Compare two lubricants by VI only when VI values have been obtained using the prescribed standard method.

## Source code
See [`main.py`](main.py).

## Test cases and outputs
- Input `100,10` → Expected output: Ratio 10.000
- Input `46,6.8` → Expected output: Ratio 6.765
- Input `150,15` → Expected output: Ratio 10.000

## Conclusion
The program compares lubricant temperature-flow behaviour and checks important safety and low-temperature properties.

> Note: Run the program and record the actual terminal output before submission. Expected outputs are included as test references.

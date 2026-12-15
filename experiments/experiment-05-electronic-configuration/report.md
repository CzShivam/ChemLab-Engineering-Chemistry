# Practical Report — Experiment 05

**Title:** Periodic Properties and Electronic Configuration  
**Course:** BT-101 Engineering Chemistry, Semester I

## Problem statement
Periodic Properties and Electronic Configuration: write and execute a Python program to perform the calculation or classification specified in the assignment.

## Chemistry concept
The Aufbau principle describes filling orbitals in increasing energy order. The assignment asks for the first 20 elements, their configurations, period, block and valence electrons.

## Algorithm
1. Read atomic number from 1 to 20. 2. Look up the element data table. 3. Display symbol, name, configuration, period, block and valence electrons. 4. Classify s/p-block elements among the first 20 as representative elements.

## Source code
See [`main.py`](main.py).

## Test cases and outputs
- Input `1` → Expected output: H Hydrogen; 1s1; period 1; s-block; 1 valence electron
- Input `8` → Expected output: O Oxygen; 1s2 2s2 2p4; period 2; p-block; 6 valence electrons
- Input `20` → Expected output: Ca Calcium; ...4s2; period 4; s-block; 2 valence electrons

## Conclusion
Electronic configuration helps explain valency, periodic position and chemical behaviour.

> Note: Run the program and record the actual terminal output before submission. Expected outputs are included as test references.

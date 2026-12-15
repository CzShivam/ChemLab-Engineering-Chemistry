# Practical Report — Experiment 06

**Title:** Wavelength to Frequency Conversion  
**Course:** BT-101 Engineering Chemistry, Semester I

## Problem statement
Wavelength to Frequency Conversion: write and execute a Python program to perform the calculation or classification specified in the assignment.

## Chemistry concept
Frequency and wavelength are related by ν = c/λ. Wavenumber is the reciprocal of wavelength when wavelength is expressed in centimetres. The speed of light is 299792458 m/s.

## Algorithm
1. Read wavelength in micrometres. 2. Validate positive wavelength. 3. Convert micrometres to metres and centimetres. 4. Calculate frequency c/λ and wavenumber 1/λ(cm). 5. Display Hz and cm⁻¹.

## Source code
See [`main.py`](main.py).

## Test cases and outputs
- Input `0.5` → Expected output: 5.995849e14 Hz; 20000 cm^-1
- Input `1.0` → Expected output: 2.997925e14 Hz; 10000 cm^-1
- Input `10.0` → Expected output: 2.997925e13 Hz; 1000 cm^-1

## Conclusion
The program converts wavelength into frequency and wavenumber, quantities commonly used in IR spectroscopy.

> Note: Run the program and record the actual terminal output before submission. Expected outputs are included as test references.

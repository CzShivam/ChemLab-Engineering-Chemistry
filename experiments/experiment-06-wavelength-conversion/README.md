# Experiment 06: Wavelength to Frequency Conversion

## Objective
Implement the programming assignment using Python.

## Chemistry concept
Frequency and wavelength are related by ν = c/λ. Wavenumber is the reciprocal of wavelength when wavelength is expressed in centimetres. The speed of light is 299792458 m/s.

## Algorithm
1. Read wavelength in micrometres. 2. Validate positive wavelength. 3. Convert micrometres to metres and centimetres. 4. Calculate frequency c/λ and wavenumber 1/λ(cm). 5. Display Hz and cm⁻¹.

## Test cases
| Test input | Expected result |
|---|---|
| `0.5` | 5.995849e14 Hz; 20000 cm^-1 |
| `1.0` | 2.997925e14 Hz; 10000 cm^-1 |
| `10.0` | 2.997925e13 Hz; 1000 cm^-1 |

## Conclusion
The program converts wavelength into frequency and wavenumber, quantities commonly used in IR spectroscopy.

## Execution
```bash
python main.py
```

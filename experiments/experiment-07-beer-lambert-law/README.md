# Experiment 07: Beer-Lambert Law Calculator

## Objective
Implement the programming assignment using Python.

## Chemistry concept
Beer-Lambert law states A = εcl, where A is absorbance, ε is molar absorptivity, c is concentration and l is optical path length.

## Algorithm
1. Read absorbance, molar absorptivity and path length. 2. Validate ε and l as positive. 3. Calculate c = A/(εl). 4. Display concentration in mol/L.

## Test cases
| Test input | Expected result |
|---|---|
| `0.5,1000,1` | 0.0005 mol/L |
| `1.0,2000,1` | 0.0005 mol/L |
| `0.2,500,2` | 0.0002 mol/L |

## Conclusion
The program calculates unknown concentration from absorbance and is used in quantitative UV-visible spectroscopy.

## Execution
```bash
python main.py
```

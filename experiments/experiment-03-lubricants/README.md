# Experiment 03: Lubricants and Their Properties

## Objective
Implement the programming assignment using Python.

## Chemistry concept
Kinematic viscosity indicates resistance to flow. The viscosity ratio compares values at 40°C and 100°C. A standards-based viscosity index (VI) requires ASTM D2270 reference values.

## Algorithm
1. Read kinematic viscosities at 40°C and 100°C. 2. Validate positive values. 3. Calculate the ratio ν40/ν100. 4. Read flash/fire, cloud/pour points. 5. Check whether fire point exceeds flash point. 6. Compare two lubricants by VI only when VI values have been obtained using the prescribed standard method.

## Test cases
| Test input | Expected result |
|---|---|
| `100,10` | Ratio 10.000 |
| `46,6.8` | Ratio 6.765 |
| `150,15` | Ratio 10.000 |

## Conclusion
The program compares lubricant temperature-flow behaviour and checks important safety and low-temperature properties.

## Execution
```bash
python main.py
```

# Experiment 02: Boiler Water Treatment and Softening

## Objective
Implement the programming assignment using Python.

## Chemistry concept
The lime-soda process uses calcium hydroxide (lime) and sodium carbonate (soda ash) to precipitate calcium and magnesium hardness. Exact stoichiometry depends on the chemical species and alkalinity.

## Algorithm
1. Read treatment volume and calcium/magnesium hardness as CaCO3. 2. Validate values. 3. For this simplified educational estimate, calculate lime equivalent as 0.74 × magnesium hardness and soda equivalent as 1.06 × calcium hardness, multiplied by water volume in litres. 4. Display method summaries and assumptions.

## Test cases
| Test input | Expected result |
|---|---|
| `1000,100,50` | Lime 37000 mg; soda 106000 mg (simplified) |
| `500,0,80` | Lime 29600 mg; soda 0 mg (simplified) |
| `100,25,25` | Lime 1850 mg; soda 2650 mg (simplified) |

## Conclusion
The program introduces theoretical softening chemical estimates and compares lime-soda, zeolite and ion-exchange processes. Full plant dosing needs complete analysis.

## Execution
```bash
python main.py
```

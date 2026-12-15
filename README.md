# ChemLab — Engineering Chemistry Programming Assignments

A responsive React-based chemistry lab suite with eight independent experiment modules, Python command-line programs, test cases, and an Electron desktop wrapper.

## Experiments
1. Water analysis and hardness (EDTA titration)
2. Boiler water treatment (lime-soda estimation and method comparison)
3. Lubricant properties (viscosity ratio, VI estimate, flash/fire and cloud/pour checks)
4. Polymer classification
5. Electronic configuration and periodic properties (first 20 elements)
6. Wavelength to frequency and wavenumber conversion
7. Beer-Lambert law concentration
8. IR functional-group identification

## Run the web app
Requires Node.js 20+.
```bash
cd web-app
npm install
npm run dev
```

## Run Python experiments
Requires Python 3.10+; no third-party packages are required.
```bash
python experiments/experiment-01-water-hardness/main.py
```
Run all included unit tests:
```bash
python -m unittest discover -s tests -v
```

## Desktop wrapper
```bash
cd desktop-app
npm install
npm start
```
For a Windows installer, use `npm run build:win` on a Windows machine.

## Important calculation notes
- Water hardness uses the assignment's stated formula: `V_EDTA × M_EDTA × 100000 / sample_volume`.
- Lime-soda treatment is a simplified theoretical estimator. Actual plant dosing requires complete water analysis,
  reagent purity, alkalinity, CO2, and the precise salt species. The web app labels its assumptions.
- Viscosity Index requires ASTM D2270 reference values. This project provides a clearly marked approximate
  educational estimator based on the common L/U/H approach only when reference values are supplied; it does not
  claim to replace a standards-compliant table lookup.
- Element configurations are supplied for the first 20 elements as required by the assignment.
- IR peak ranges follow the assignment's sample data; ranges are indicative and may overlap in real spectra.

## Academic deliverables
Each experiment folder contains a Python program, algorithm, concept notes, at least three sample test cases,
and a conclusion. Flowcharts are supplied in Mermaid format in `documentation/flowcharts/`.

Prepared as a learning aid. Review outputs and adapt explanations to your instructor's preferred conventions.

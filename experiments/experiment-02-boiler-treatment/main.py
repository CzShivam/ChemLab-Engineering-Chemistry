def estimate_chemicals(volume_l, calcium_hardness, magnesium_hardness):
    if volume_l <= 0 or calcium_hardness < 0 or magnesium_hardness < 0:
        raise ValueError("Volume must be positive; hardness values cannot be negative.")
    # Simplified teaching estimate only; inputs are expressed as mg/L as CaCO3.
    lime_mg = volume_l * magnesium_hardness * 0.74
    soda_mg = volume_l * calcium_hardness * 1.06
    return lime_mg, soda_mg

METHODS = {
 "Lime-soda": "Precipitates Ca2+ and Mg2+ as sparingly soluble compounds. Advantage: economical for large volumes.",
 "Zeolite": "Exchanges sodium ions for calcium and magnesium ions. Advantage: compact and easy to operate.",
 "Ion exchange": "Uses cation and anion resins to remove dissolved ions. Advantage: produces very low-mineral water."
}

if __name__ == "__main__":
    try:
        vol = float(input("Water volume (L): "))
        ca = float(input("Calcium hardness (mg/L as CaCO3): "))
        mg = float(input("Magnesium hardness (mg/L as CaCO3): "))
        lime, soda = estimate_chemicals(vol, ca, mg)
        print(f"Estimated lime: {lime:.2f} mg; estimated soda: {soda:.2f} mg")
        print("NOTE: Simplified educational estimate; verify full stoichiometry and alkalinity before real dosing.")
        for name, desc in METHODS.items(): print(f"\n{name}: {desc}")
    except ValueError as exc: print("Input error:", exc)

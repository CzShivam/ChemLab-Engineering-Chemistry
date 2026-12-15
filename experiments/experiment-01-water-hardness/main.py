def calculate_hardness(edta_ml, molarity, sample_ml):
    if edta_ml < 0 or molarity <= 0 or sample_ml <= 0:
        raise ValueError("EDTA volume must be non-negative; molarity and sample volume must be positive.")
    return edta_ml * molarity * 100000 / sample_ml

def category(hardness):
    if hardness <= 60: return "Soft"
    if hardness <= 120: return "Moderately hard"
    if hardness <= 180: return "Hard"
    return "Very hard"

def hardness_percentages(temporary, permanent):
    if temporary < 0 or permanent < 0 or temporary + permanent == 0:
        raise ValueError("Hardness values must be non-negative and total must be positive.")
    total = temporary + permanent
    return temporary / total * 100, permanent / total * 100

if __name__ == "__main__":
    try:
        v = float(input("EDTA volume (mL): "))
        m = float(input("EDTA molarity (mol/L): "))
        s = float(input("Water sample volume (mL): "))
        h = calculate_hardness(v, m, s)
        print(f"Total hardness: {h:.2f} mg/L as CaCO3 ({category(h)})")
        choice = input("Calculate temporary/permanent percentages? (y/n): ").lower()
        if choice == "y":
            t = float(input("Temporary hardness: "))
            p = float(input("Permanent hardness: "))
            tp, pp = hardness_percentages(t, p)
            print(f"Temporary: {tp:.2f}% | Permanent: {pp:.2f}%")
    except ValueError as exc: print("Input error:", exc)

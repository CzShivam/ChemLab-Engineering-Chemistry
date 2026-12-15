def concentration(absorbance, molar_absorptivity, path_length):
    if molar_absorptivity <= 0 or path_length <= 0:
        raise ValueError("Molar absorptivity and path length must be positive.")
    if absorbance < 0: raise ValueError("Absorbance cannot be negative.")
    return absorbance / (molar_absorptivity * path_length)

if __name__ == "__main__":
    try:
        a=float(input("Absorbance: "))
        eps=float(input("Molar absorptivity (L mol^-1 cm^-1): "))
        path=float(input("Path length (cm): "))
        print(f"Concentration: {concentration(a,eps,path):.6g} mol/L")
    except ValueError as exc: print("Input error:",exc)

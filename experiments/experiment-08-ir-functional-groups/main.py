def identify_group(peak):
    if peak <= 0: raise ValueError("IR wavenumber must be positive.")
    if 3200 <= peak <= 3600: return "O-H"
    if 2850 <= peak <= 3000: return "C-H"
    if abs(peak - 1700) <= 35: return "C=O (near 1700 cm^-1)"
    return "No match in the assignment sample ranges"

if __name__ == "__main__":
    try:
        value=float(input("IR peak wavenumber (cm^-1): "))
        print("Probable functional group:",identify_group(value))
    except ValueError as exc: print("Input error:",exc)

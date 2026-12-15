def viscosity_ratio(v40, v100):
    if v40 <= 0 or v100 <= 0: raise ValueError("Viscosities must be positive.")
    return v40 / v100

def validate_points(flash, fire):
    return fire > flash

def viscosity_index(v40, v100, L, U):
    """ASTM D2270 form using supplied tabulated L and U values.

    L and U must be looked up for the measured 100 C viscosity from the
    applicable ASTM D2270 reference table. H is the measured 40 C viscosity.
    """
    if min(v40, v100, L, U) <= 0:
        raise ValueError("Viscosities and ASTM reference values L and U must be positive.")
    if L == U:
        raise ValueError("ASTM reference values L and U cannot be equal.")
    if v40 > U:
        if L == v40:
            raise ValueError("L and measured viscosity H cannot be equal.")
        return ((L - U) / (L - v40)) * 100.0
    import math
    n = (math.log10(v40) - math.log10(U)) / math.log10(v100)
    return ((10 ** n - 1) / 0.00715) + 100.0

def compare_vi(vi_a, vi_b):
    if vi_a == vi_b: return "Both lubricants have equal VI"
    return "Lubricant A has higher VI" if vi_a > vi_b else "Lubricant B has higher VI"

if __name__ == "__main__":
    try:
        a = float(input("Kinematic viscosity at 40 C (mm2/s): "))
        b = float(input("Kinematic viscosity at 100 C (mm2/s): "))
        print(f"Viscosity ratio (v40/v100): {viscosity_ratio(a,b):.3f}")
        flash = float(input("Flash point (C): "))
        fire = float(input("Fire point (C): "))
        print("Fire point is higher than flash point." if validate_points(flash,fire) else "Check values: fire point is not higher.")
        cloud = float(input("Cloud point (C): "))
        pour = float(input("Pour point (C): "))
        print(f"Cloud point: {cloud} C; pour point: {pour} C")
        print("For VI, enter ASTM D2270 table values for this 100 C viscosity.")
        L = float(input("ASTM D2270 L reference value: "))
        U = float(input("ASTM D2270 U reference value: "))
        print(f"Viscosity Index (ASTM D2270): {viscosity_index(a,b,L,U):.2f}")
    except ValueError as exc: print("Input error:", exc)

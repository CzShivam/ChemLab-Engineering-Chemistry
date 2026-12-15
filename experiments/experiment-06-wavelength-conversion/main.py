C = 299792458.0  # m/s

def convert_wavelength(micrometres):
    if micrometres <= 0: raise ValueError("Wavelength must be positive.")
    wavelength_m = micrometres * 1e-6
    wavelength_cm = micrometres * 1e-4
    frequency_hz = C / wavelength_m
    wavenumber_cm = 1 / wavelength_cm
    return frequency_hz, wavenumber_cm

if __name__ == "__main__":
    try:
        lam=float(input("Wavelength (micrometres): "))
        f,wn=convert_wavelength(lam)
        print(f"Frequency: {f:.6e} Hz")
        print(f"Wavenumber: {wn:.2f} cm^-1")
    except ValueError as exc: print("Input error:",exc)

"""Small standard-library helpers for Engineering Chemistry assignments."""
def positive(name, value):
    value = float(value)
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero")
    return value

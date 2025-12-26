# utils/helpers.py

def sanitize_input(value: str) -> str:
    """
    Performs basic input sanitation by removing leading/trailing whitespace.
    """
    return value.strip()
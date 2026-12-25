def read_number(text, low, high):
    """
    Yek adad-e sahih-e dorost az karbar migirad.

    Args:
        text: payami ke be karbar neshan dade mishavad
        low: kuchaktarin adad-e mojaz
        high: bozorgtarin adad-e mojaz

    Returns:
        adadi ke karbar vared karde
    """
    while True:
        value = input(text).strip()
        if value.isdecimal() and low <= int(value) <= high:
            return int(value)
        print("Ye adad az", low, "ta", high, "vared kon")

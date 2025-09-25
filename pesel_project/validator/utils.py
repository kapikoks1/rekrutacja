from datetime import datetime

def validate_pesel(pesel):
    if len(pesel) != 11 or not pesel.isdigit():
        return False, None, None

    weights = [1, 3, 7, 9, 1, 3, 7, 9, 1, 3]
    checksum = sum(int(p) * w for p, w in zip(pesel[:10], weights))
    control_digit = (10 - checksum % 10) % 10

    if control_digit != int(pesel[-1]):
        return False, None, None

    # Obliczenie daty urodzenia
    year = int(pesel[0:2])
    month = int(pesel[2:4])
    day = int(pesel[4:6])

    if month > 80:
        year += 1800
        month -= 80
    elif month > 60:
        year += 2200
        month -= 60
    elif month > 40:
        year += 2100
        month -= 40
    elif month > 20:
        year += 2000
        month -= 20
    else:
        year += 1900

    try:
        birth_date = datetime(year, month, day).date()
    except ValueError:
        return False, None, None

    # Płeć
    gender = 'Kobieta' if int(pesel[9]) % 2 == 0 else 'Mężczyzna'

    return True, birth_date, gender

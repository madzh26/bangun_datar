import math

def hitung_luas(alas: float, kaki: float) -> float:
    return 0.5 * alas * math.sqrt(kaki ** 2 - (alas / 2) ** 2)

def hitung_keliling(alas: float, kaki: float) -> float:
    return alas + (2 * kaki)
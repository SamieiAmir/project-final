



import random
import math

TOOL = 20


koochik = []
bozorg = []
adad = []
alamat = []

for code in range(33, 127):
    harf = chr(code)

    if harf.islower():
        koochik.append(harf)
    elif harf.isupper():
        bozorg.append(harf)
    elif harf.isdigit():
        adad.append(harf)
    else:
        alamat.append(harf)

daste_ha = [koochik, bozorg, adad, alamat]
hame = koochik + bozorg + adad + alamat
N = len(hame)


def ghabool(ramz):
    for daste in daste_ha:
        peyda = False
        for harf in ramz:
            if harf in daste:
                peyda = True
        if not peyda:
            return False
    return True


def sakht_ramz():
    while True:
        ramz = ""
        for i in range(TOOL):
            ramz += random.choice(hame)
        if ghabool(ramz):
            return ramz


def tedad_halat():
    kol = 0
    for s in range(16):
        n = N
        mosbat_manfi = 1
        for i in range(4):
            if (s // 2 ** i) % 2 == 1:
                n -= len(daste_ha[i])
                mosbat_manfi *= -1
        kol += mosbat_manfi * n ** TOOL
    return kol



def jaygasht(ramz):
    natije = math.factorial(len(ramz))
    for harf in set(ramz):
        natije //= math.factorial(ramz.count(harf))
    return natije


ramz = sakht_ramz()
halat = tedad_halat()

P = jaygasht(ramz)
ehtemal = 1 - math.perm(N, TOOL) / N ** TOOL
sal = halat / 2 / 10**10 / (60 * 60 * 24 * 365)

print("Ramz-e shoma:", ramz)
print("Tedad-e jaygasht-ha:", P)
print("Logaritm-e jaygasht:", round(math.log2(P), 2))
print("Ehtemal-e karakter-e tekrari (darsad):", round(ehtemal * 100, 1))
print("Tarkib C(N, L):", math.comb(N, TOOL))
print("Zaman-e taghribi-ye shekastan (sal):", round(sal, 2))


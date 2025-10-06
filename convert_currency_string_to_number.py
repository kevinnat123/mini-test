# My First Gen (Oct 2025)
def mapping_angka(angka):
    mapping = {
        "satu": 1, "dua": 2, "tiga": 3, "empat": 4, "lima": 5, 
        "enam": 6, "tujuh": 7, "delapan": 8, "sembilan": 9, "se": 1
    }
    return mapping.get(angka) or ""

def puluhan(nilai):
    if nilai.find("puluh") > 0:
        splitted = nilai.split("puluh")
        angka = mapping_angka(splitted[0])
        angka *= 10
        if splitted[1]:
            angka += mapping_angka(splitted[1])
        return angka
    elif nilai.find("belas") > 0:
        return mapping_angka(nilai.split("belas")[0]) + 10
    
def ratusan(nilai):
    if nilai.find("ratus") > 0:
        splitted = nilai.split("ratus")
        angka = mapping_angka(splitted[0])
        angka *= 100
        if len(splitted) > 1 and splitted[1]:
            angka += puluhan(splitted[1])
        return angka
    return puluhan(nilai)
    
def ribuan(nilai):
    if nilai.find("ribu") > 0:
        splitted = nilai.split("ribu")
        angka = ratusan(splitted[0])
        angka *= 1000
        if len(splitted) > 1 and splitted[1]:
            angka += ratusan(splitted[1])
        return angka
    return ratusan(nilai)
    
def jutaan(nilai):
    if nilai.find("juta") > 0:
        splitted = nilai.split("juta")
        angka = ribuan(splitted[0])
        angka *= 1000000
        if len(splitted) > 1 and splitted[1]:
            angka += ribuan(splitted[1])
        return angka
    return ribuan(nilai)

def main_func(nilai):
    nilai = "".join(nilai.lower().split(" "))
    return jutaan(nilai)

# t1 = "Seratus dua puluh lima ribu empat ratus lima belas"
# t2 = "Empat puluh tujuh juta sembilan ratus sembilan puluh enam ribu sebelas"
# t3 = "Tujuh puluh ribu lima puluh sembilan"

# print(main_func(t1), main_func(t2), main_func(t3))
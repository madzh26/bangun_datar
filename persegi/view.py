from . import core
def tampilkan():    
    print("=== Jajar Genjang ===")   
    sisi_a = float(input("Masukkan alas (a): "))
    sisi_t = float(input("Masukkan tinggi (t): "))
    sisi_b = float(input("Masukkan sisi miring (b): "))
    print(f"Luas     : {core.luas(sisi_a, sisi_t):.2f}")
    print(f"Keliling : {core.keliling(sisi_a, sisi_b):.2f}")
    


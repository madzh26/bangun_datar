from . import core 

def tampilkan():
      print("=== Jajar Genjang ===")
      alas = float(input("Masukkan alas (a): "))
      tinggi =  float(input("Masukkan tinggi (t): "))
      sisi_b = float(input("Masukkan sisi miring (b): "))
      print(f"Luas     : {core.luas(alas, tinggi):.2f}")
      print(f"Keliling : {core.keliling(alas, sisi_b):.2f}")
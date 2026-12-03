from . import core 

def tampilkan(): 
   print("=== Trapesium ===")
   sisi_a =  float(input("Masukkan sisi sejajar a: "))
   sisi_b = float(input("Masukkan sisi sejajar b: "))
   tinggi = float(input("Masukkan tinggi (t): "))
   sisi_c = float(input("Masukkan sisi miring c: "))
   sisi_d = float(input("Masukkan sisi miring d: "))
   print(f"Luas     : {core.luas(sisi_a, sisi_b, tinggi):.2f}")   
   print(f"Keliling : {core.keliling(sisi_a, sisi_b, sisi_c, sisi_d):.2f}")
   
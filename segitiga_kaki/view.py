import os

from segitiga_kaki.core import hitung_keliling, hitung_luas

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segitiga Kaki")
        print("------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Keluar")

        pilihan: int = (int(input("Masukkan opsi: ")))

        if pilihan == 0:
            os.system("cls")
            break
        else:
            alas: int = int( input("Masukkan nilai alas: ") )
            kaki: int = int( input("Masukkan nilai kaki: ") )
            match pilihan:
                case 1:
                    print(f"keliling segitiga_kaki= {hitung_keliling(alas, kaki)}")
                case 2:
                    print(f"luas segitiga_kaki= {hitung_luas(alas, kaki)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")
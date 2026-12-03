import os

from segi_lima.core import hitung_keliling, hitung_luas

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segi Lima")
        print("--------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Keluar")

        pilihan: int = (int(input("Masukkan opsi: ")))

        if pilihan == 0:
            os.system("cls")
            break
        else:
            sisi: int = int( input("Masukkan nilai sisi: ") )
            match pilihan:
                case 1:
                    print(f"keliling segi_lima= {hitung_keliling(sisi)}")
                case 2:
                    print(f"luas segi_lima= {hitung_luas(sisi)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")
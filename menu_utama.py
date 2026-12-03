import os

from belah_ketupat import view as view_belah
from segi_enam import view as view_segi

def tampilkan_menu() -> None:
    while True:
        print("Kalkulator Bangun Datar")
        print("-----------------------")
        print("1. Belah Ketupat")
        print("2. Segi Enam")
        print("0. Keluar")

        pilihan: int = int(input("Masukkan Opsi: "))

      
        match pilihan:
            case 1:
                os.system("cls")
                view_belah.tampilkan_submenu()
            case 2:
                os.system("cls")
                view_segi.tampilkan_submenu()
            case 0:
                os.system("cls")
                print("Thanks Mas/Mba")
                break
            case _:
                print("Pilihan Tidak Sesuai. Silahkan Ulangi Lagi")
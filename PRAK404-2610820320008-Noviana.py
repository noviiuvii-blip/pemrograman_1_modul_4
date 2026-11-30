while True:
    print("""Pilih program
1. Penjumlahan
2. Pengurangan
3. Perkalian
4. Pembagian
5. Exit""")
    pilihan = int(input("Masukkan Pilihan : "))

    if pilihan == 5:
        print("Terimakasih, telah menggunakan kalkulator NOVIANA")
        break

    if pilihan < 1 or pilihan > 5:
        print("Input anda salah, silahkan coba lagi")
        continue

    nilai_pertama = float(input("Masukkan nilai pertama : "))

    while True:
        nilai_kedua = float(input("Masukkan nilai kedua : "))
        if pilihan == 4 and nilai_kedua == 0:
            print("Tidak bisa membagi angka dengan 0 silahkan input angka ulang\n")
            continue
        else:
            break

    match pilihan:
        case 1:
            hasil = nilai_pertama + nilai_kedua
            operasi = "Penjumlahan"
        case 2:
            hasil = nilai_pertama - nilai_kedua
            operasi = "Pengurangan"
        case 3:
            hasil = nilai_pertama * nilai_kedua
            operasi = "Perkalian"
        case 4:
            hasil = nilai_pertama / nilai_kedua
            operasi = "Pembagian"
        case _:
            break

    print(f"Hasil {operasi} antara {nilai_pertama:.2f} dengan {nilai_kedua:.2f} adalah {hasil:.2f}")

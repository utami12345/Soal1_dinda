total = 0
jumlah_genap = 0
jumlah_ganjil = 0

while True:
    try:
        angka = int(input("Masukkan Bilangan Bulat:"))
    except ValueError:
        print ("Input harus berupa angka")
        continue
        
    if angka > 0:
        print ("Bilangan Yang Kamu Masukkan Positif")
    elif angka < 0:
        print ("Bilangan Yang Kamu Masukkan Negatif")
    else:
        print ("Bilangan Yang Kamu Masukkan Nol")

    if angka % 2 == 0:
        print ("Bilangan Yang Kamu Masukkan adalah genap")
        jumlah_genap += 1
    else:
        print("Bilangan Yang Kamu Masukkan Ganjil")
        jumlah_ganjil += 1

    total += 1

    ulang = input ("Kamu Inggin Menginput Angka Lagi (y/n): ").lower()
    if ulang != 'y':
        break
        
print("\n RINGKASAN")
print("Jumlah Bilangan:", total)
print("Jumlah Bilangan Genap:", jumlah_genap)
print("Jumlah Bilangan Ganjil:", jumlah_ganjil)
# Program GEROBAK FRIED CHICKEN versi sederhana

menu = {
    "D": ("Dada", 2500),
    "P": ("Paha", 2000),
    "S": ("Sayap", 1500)
}

print("GEROBAK FRIED CHICKEN")
print("-----------------------------")
print("Kode  Jenis Potong  Harga")
for kode, (nama, harga) in menu.items():
    print(f"{kode} {nama} Rp {harga}")
print("-----------------------------")

total = 0
pesanan = []

jumlah_jenis = int(input("Berapa jenis potong yang dibeli? "))

for i in range(jumlah_jenis):
    kode = input(f"Jenis ke-{i+1} (D/P/S): ").upper()
    if kode in menu:
        banyak = int(input("Jumlah potong: "))
        nama, harga = menu[kode]
        jumlah = harga * banyak
        pesanan.append((nama, harga, banyak, jumlah))
        # total += jumlah
        total = total + jumlah
    else:
        print("Kode tidak valid, diabaikan.")

# Tampilkan struk
print("Struk Pembelian")
print("----------------------------------")
print("Jenis     Harga   Banyak  Jumlah")
for nama, harga, banyak, jumlah in pesanan:
    print(f"{nama} Rp {harga} {banyak} Rp {jumlah}")
print("----------------------------------")
pajak = int(total * 0.10)
print(f"Total     : Rp {total}")
print(f"Pajak 10% : Rp {pajak}")
print(f"Bayar     : Rp {total + pajak}")
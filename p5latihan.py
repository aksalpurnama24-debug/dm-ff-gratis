# PROGRAM GEROBAK FRIED CHICKEN
# Menu
harga_dada = 2500   
harga_paha = 2000   
harga_sayap = 1500

print("\n======PROGRAM GEROBAK FRIED CHICKEN======")
print("Kode  Jenis      Harga")
print("D     Dada       Rp", harga_dada)
print("P     Paha       Rp", harga_paha)
print("S     Sayap      Rp", harga_sayap)
print("-" * 36)

# input jumlah jenis yang dibeli
n = int(input("Banyak Jenis : "))

# penampung hasil baris dan total
baris = []       # simpan ringkasan tiap item
total = 0        # total sebelum pajak

# loop input tiap jenis
for i in range(1, n + 1):
    print("\nJenis ke-", i, sep="")
    kode = input("Kode Potong [D/P/S] : ").strip().upper()
    qty  = int(input("Banyak Beli        : "))

    # tentukan nama & harga
    if kode == "D":
        nama, hs = "Dada", harga_dada
    elif kode == "P":
        nama, hs = "Paha", harga_paha
    elif kode == "S":
        nama, hs = "Sayap", harga_sayap
    else:
        print("Kode tidak dikenal, lewati.")
        continue

    jumlah = hs * qty           # subtotal
    total += jumlah
    baris.append((nama, hs, qty, jumlah))  # simpan baris

# hitung pajak 10% dan total bayar
pajak = int(total * 0.10)
total_bayar = total + pajak

# cetak struk
print("\nGEROBAK FRIED CHICKEN")
print("No  Jenis   Harga   Qty   Jumlah")
no = 1
for nama, hs, qty, jumlah in baris:
    print(f"{no:<3} {nama:<6} Rp{hs:<6} {qty:<4} Rp{jumlah}")
    no += 1

print("-" * 36)
print("Jumlah Bayar    : Rp", total)
print("Pajak 10%       : Rp", pajak)
print("Total Bayar     : Rp", total_bayar)
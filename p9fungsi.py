#koding dengan fungsi
panjang1 = 10
lebar1 = 5
luas1 = panjang1 * lebar1
print("Luas 1 =", luas1)

panjang2 = 4
lebar2 = 3
luas2= panjang2 * lebar2
print("Luas 2 =", luas2)

panjang3 = 5 
lebar3 = 4
luas3 = panjang3 * lebar3
print("Luas 3 =", luas3)



#koding dengan fungsi
print("===========")
def hitung_luas(panjang, lebar):
    """fungsi untuk menghitung luas persegi panjang"""
    return panjang*lebar

print("Luas 1 =", hitung_luas(10,5)) 
print("Luas 2 =", hitung_luas(14,3))
print("Luas 3 =", hitung_luas(12,6))

#yyyy
def sapa(nama):
    '''fungsi untuk menyapa nama'''
    print(f"Hi, {nama} apa kabar?")
sapa("Naisya")

#variabel global
def sum (arg1, arg2):
    '''Menambahkan variabel dan mengembalikan hasilnya'''
    total = arg1 + arg2
    #total disini adalah variabel local
    print("Di dalam fungsi nilai total :",total)
    return total
#pemanggilan fungsi
sum(10,20)
print("Di luar fungsi nilai total: ",total)
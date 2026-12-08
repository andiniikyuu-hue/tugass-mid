# NIM: 22615040
# Nama: Andini
# Soal 2 - Nota Pembelian Paket Praktikum

nama_paket = input("Masukkan nama paket: ")
harga = float(input("Masukkan harga paket: Rp"))
jumlah = int(input("Masukkan jumlah pembelian: "))

subtotal = harga * jumlah

if subtotal >= 150000:
    diskon = subtotal * 0.10
else:
    diskon = 0

bayar = subtotal - diskon

print("\n========== NOTA PEMBELIAN ==========")
print(f"Nama Paket : {nama_paket}")
print(f"Harga      : Rp{harga:,.2f}")
print(f"Jumlah     : {jumlah}")
print(f"Subtotal   : Rp{subtotal:,.2f}")
print(f"Diskon     : Rp{diskon:,.2f}")
print(f"Total Bayar: Rp{bayar:,.2f}")
print("====================================")
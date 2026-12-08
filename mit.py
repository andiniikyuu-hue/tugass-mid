
# NIM: 22615040
# Nama: Andini
# Soal 1 - Kartu Peserta Praktikum

# Memasukkan data peserta
nama = input("Masukkan Nama: ")
nim = input("Masukkan NIM: ")
kelas = input("Masukkan Kelas: ")

# Membersihkan dan mengubah format data
nama = nama.strip().title()
kelas = kelas.strip().upper()

# Membuat kode peserta
kode = kelas + "-" + nim[-3:]

# Menampilkan kartu peserta
print("\n========== KARTU PESERTA ==========")
print(f"{'Nama':<10}: {nama}")
print(f"{'NIM':<10}: {nim}")
print(f"{'Kelas':<10}: {kelas}")
print(f"{'Kode':<10}: {kode}")
print("===================================")

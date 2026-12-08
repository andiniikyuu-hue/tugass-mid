
# NIM: 22615040
# Nama: Andini
# Soal 4 - Antrean Konsultasi Mahasiswa

# Membuat list antrean awal
antrean = ["Andi", "Budi", "Citra"]

# Menentukan nama baru dan nama prioritas
nama_baru = "Dinda"
nama_prioritas = "Eko"

# Menambahkan nama baru di belakang antrean
antrean.append(nama_baru)

# Menyisipkan nama prioritas di depan antrean
antrean.insert(0, nama_prioritas)

# Melayani dan mengeluarkan orang pertama
dilayani = antrean.pop(0)

# Menampilkan hasil antrean
print("\n===== ANTREAN KONSULTASI MAHASISWA =====")
print(f"Nama yang dilayani : {dilayani}")
print(f"Sisa antrean       : {antrean}")
print(f"Jumlah orang       : {len(antrean)}")
print(f"Dua nama terdepan  : {antrean[:2]}")
print("========================================")

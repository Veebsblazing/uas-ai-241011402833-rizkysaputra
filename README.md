# Sistem Pakar Diagnosis Masalah WiFi/Internet
 
Proyek UAS Kecerdasan Buatan (Kategori A: Sistem Pakar Cerdas).
 
| | |
|---|---|
| Nama | Rizky Saputra |
| NIM | 241011402833 |
| Kelas | 05TPLE014 |
| Program Studi | Teknik Informatika |
| Mata Kuliah | Kecerdasan Buatan |
| Dosen Pengampu | HARDIANSYAH S.Kom., M.M., M.Kom. |
| Tahun Akademik | 2026 |
 
## Deskripsi
 
Aplikasi ini mendiagnosis penyebab masalah koneksi WiFi/internet. Pengguna memilih gejala
beserta tingkat keyakinannya, lalu sistem menampilkan diagnosis, tingkat keyakinan (%),
aturan yang aktif, langkah inferensi, dan saran penanganan.
 
Aplikasi ini adalah prototipe akademik dan bukan pengganti pemeriksaan teknisi jaringan.
 
## Metode
 
Dua mekanisme penalaran yang saling melengkapi:
 
1. **Forward Chaining**: sebuah aturan aktif jika semua gejala pada bagian IF dipilih pengguna.
2. **Certainty Factor (CF)**: menghitung tingkat keyakinan kesimpulan.
   - CF premis = nilai terkecil dari gejala dalam aturan (operator AND)
   - CF aturan = CF pakar x CF premis
   - CF gabungan (beberapa aturan, diagnosis sama) = CF1 + CF2 x (1 - CF1)
 
Skala keyakinan pengguna: Tidak = 0, Sedikit yakin = 0,4, Cukup yakin = 0,6, Yakin = 0,8, Sangat yakin = 1,0.
 
## Basis Pengetahuan
 
- 11 gejala (G01 sampai G11)
- 6 diagnosis (P01 sampai P06)
- 14 aturan (R01 sampai R14)
 
Sumber bobot CF pakar: [ISI SUMBER: jurnal / buku / wawancara teknisi]
 
## Struktur Berkas
 
| Berkas | Fungsi |
|---|---|
| `knowledge_base.py` | Gejala, diagnosis, aturan, dan skala keyakinan |
| `inference_engine.py` | Mesin inferensi (forward chaining + CF) dan validasi input |
| `app.py` | Antarmuka web (Streamlit) |
| `requirements.txt` | Daftar dependensi |
 
## Cara Menjalankan
 
Prasyarat: Python 3.10 atau lebih baru.
 
```bash
# 1. pasang dependensi
python -m pip install -r requirements.txt
 
# 2. (opsional) uji mesin inferensi di terminal
python inference_engine.py
 
# 3. jalankan aplikasi web
python -m streamlit run app.py
```
 
Aplikasi terbuka di `http://localhost:8501`. Di Windows, jika `python` tidak dikenali, gunakan `py`.
 
## Cara Menggunakan
 
1. Buka menu **Konsultasi**.
2. Pilih tingkat keyakinan untuk setiap gejala yang dialami.
3. Klik **Diagnosis** untuk melihat hasil, aturan aktif, dan langkah inferensi.
4. Klik **Ulangi** untuk mencoba skenario lain.
 
## Contoh Input dan Hasil
 
| Input | Hasil |
|---|---|
| G05 = Yakin, G02 = Sangat yakin | P01 Gangguan ISP / kabel WAN, 87,7% |
| G06 = Yakin, G03 = Cukup yakin, G04 = Sangat yakin | P02 Sinyal lemah / interferensi, 77,1% |
| G09 = Yakin | P04 Masalah DNS, 56,0% |
 
Hasil pengujian lengkap (6 skenario) ada di laporan.
 
## Penggunaan AI Generatif
 
[ISI SESUAI KENYATAAN: alat yang dipakai, tujuan penggunaan, dan bagian yang dibantu.]
 
## Keterbatasan
 
- Bobot CF pakar bergantung pada sumber yang digunakan dan belum divalidasi oleh banyak pakar.
- Sistem hanya mengenali 11 gejala dan 6 penyebab.
- Satu gejala umum yang berdiri sendiri (misalnya internet lambat) tidak memicu aturan apa pun.
 
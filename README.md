# Sistem Pakar Diagnosis Masalah WiFi/Internet

Proyek UAS mata kuliah Kecerdasan Buatan, Kategori A (Sistem Pakar Cerdas), dengan metode **Forward Chaining** dan **Certainty Factor (CF)**.

| | |
|---|---|
| Nama | Rizky Saputra |
| NIM | 241011402833 |
| Kelas | 05TPLE014 |
| Program Studi | Teknik Informatika |
| Fakultas | Ilmu Komputer, Universitas Pamulang |
| Mata Kuliah | Kecerdasan Buatan |
| Dosen Pengampu | HARDIANSYAH S.Kom., M.M., M.Kom. |
| Tahun Akademik | 2026/2027 |

## Deskripsi

Aplikasi ini mendiagnosis penyebab masalah koneksi WiFi/internet. Pengguna memilih gejala beserta tingkat keyakinannya, lalu sistem menampilkan diagnosis, persentase keyakinan, solusi, aturan yang aktif, dan langkah inferensi.

Aplikasi ini adalah **prototipe akademik** dan bukan pengganti pemeriksaan teknisi jaringan.

![Halaman Beranda](docs/beranda.png)

## Fitur

- Beranda berisi petunjuk penggunaan dan cara kerja singkat
- Form konsultasi dengan 11 gejala dan lima tingkat keyakinan
- Validasi masukan (masukan kosong ditolak dengan pesan kesalahan)
- Hasil diagnosis berurutan dari keyakinan tertinggi, lengkap dengan solusi
- Tabel aturan aktif dan langkah inferensi lengkap
- Tombol **Ulangi** untuk mencoba skenario lain
- Halaman Basis Pengetahuan (gejala, diagnosis, aturan)

## Metode

Dua mekanisme penalaran yang saling melengkapi:

1. **Forward Chaining**: sebuah aturan aktif jika semua gejala pada bagian IF dipilih pengguna.
2. **Certainty Factor (CF)**: menghitung tingkat keyakinan kesimpulan.
   - CF premis = nilai terkecil dari gejala dalam aturan (operator AND)
   - CF aturan = CF pakar x CF premis
   - CF gabungan (beberapa aturan, diagnosis sama) = CF1 + CF2 x (1 - CF1)

Skala keyakinan pengguna: Tidak = 0, Sedikit yakin = 0,4, Cukup yakin = 0,6, Yakin = 0,8, Sangat yakin = 1,0.

**Alasan pemilihan metode.** Pengguna memilih gejala di awal konsultasi, sehingga penalaran dari fakta menuju kesimpulan (forward chaining) sesuai dengan kasus ini. CF dipilih karena pengguna maupun pakar tidak selalu yakin, dan hasil perhitungannya dapat ditampilkan langkah demi langkah. Kombinasi forward chaining dan CF juga sudah dipakai pada penelitian diagnosis jaringan (lihat bagian Referensi).

## Basis Pengetahuan

- 11 gejala (G01 sampai G11)
- 6 diagnosis (P01 sampai P06)
- 14 aturan (R01 sampai R14)

### Diagnosis

| Kode | Diagnosis |
|---|---|
| P01 | Gangguan ISP / kabel WAN |
| P02 | Sinyal lemah / interferensi |
| P03 | Bandwidth penuh / terlalu banyak perangkat |
| P04 | Masalah DNS |
| P05 | Konflik IP / DHCP bermasalah |
| P06 | Router overheat / perlu restart / hardware bermasalah |

Daftar lengkap gejala, aturan, dan bobot ada di `knowledge_base.py` dan pada menu **Basis Pengetahuan** di aplikasi.

### Sumber pengetahuan dan bobot CF

Gejala, penyebab, dan solusi disusun dari pengetahuan umum tentang pemecahan masalah WiFi, lalu dibandingkan dengan penelitian terdahulu pada diagnosis jaringan (lihat Referensi). **Bobot CF pakar ditetapkan oleh penulis sebagai nilai awal** berdasarkan perkiraan kekuatan hubungan gejala dan penyebab: pada umumnya aturan dengan dua gejala diberi bobot lebih tinggi daripada aturan dengan satu gejala, dan gejala yang sangat khas diberi bobot tinggi. Bobot ini belum divalidasi oleh pakar jaringan, sehingga persentase keyakinan sebaiknya dibaca sebagai peringkat kemungkinan.

## Struktur Berkas

| Berkas | Fungsi |
|---|---|
| `knowledge_base.py` | Gejala, diagnosis, aturan, dan skala keyakinan |
| `inference_engine.py` | Mesin inferensi (forward chaining + CF) dan validasi masukan |
| `app.py` | Antarmuka web (Streamlit) |
| `requirements.txt` | Daftar dependensi |
| `docs/` | Tangkapan layar untuk dokumentasi |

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

![Hasil skenario S1](docs/hasil-s1.png)

## Pengujian

Enam skenario diuji, dan hasil aplikasi dibandingkan dengan perhitungan manual. Seluruhnya sesuai.

| No | Input | Hasil |
|---|---|---|
| S1 | G05 = Yakin, G02 = Sangat yakin | P01 Gangguan ISP / kabel WAN, 87,7% (R01 dan R02 digabung) |
| S2 | G06 = Yakin, G03 = Cukup yakin, G04 = Sangat yakin | P02 Sinyal lemah / interferensi, 77,1% |
| S3 | G09 = Yakin | P04 Masalah DNS, 56,0% (hanya R08 aktif) |
| S4 | G08 = Sangat yakin, G03 = Yakin, G10 = Yakin, G04 = Cukup yakin | P03 Bandwidth penuh 87,2% dan P06 Router overheat 73,0% |
| S5 | Semua gejala = Tidak | Pesan kesalahan (validasi masukan) |
| S6 | G03 = Yakin saja | Tidak ada aturan aktif dan tidak ada diagnosis |

![Hasil skenario S4](docs/hasil-s4.png)

## Keterbatasan

- Bobot CF pakar masih nilai awal dan belum divalidasi oleh pakar jaringan.
- Sistem hanya mengenali 11 gejala dan 6 penyebab.
- Satu gejala umum yang berdiri sendiri (misalnya internet lambat) tidak memicu aturan apa pun.
- Sistem hanya menangani bukti positif dan tidak menangani gejala yang saling bertentangan.
- Pengujian dilakukan oleh penulis dan belum melibatkan pengguna atau pakar sebenarnya.

## Penggunaan AI Generatif

Penulis menggunakan **Claude (Anthropic)**, asisten AI generatif, sebagai alat bantu untuk:

- merancang kerangka kode mesin inferensi dan antarmuka Streamlit,
- membimbing perhitungan manual certainty factor,
- menyusun draf laporan.

Penulis menjalankan dan menguji seluruh kode, melakukan perhitungan manual, dan memeriksa isi laporan.

## Referensi

- Arhami, M. (2005). *Konsep Dasar Sistem Pakar*. Yogyakarta: Andi Offset.
- Giarratano, J. C., & Riley, G. D. (2005). *Expert Systems: Principles and Programming* (4th ed.). Boston: Thomson Course Technology.
- Kusumadewi, S. (2003). *Artificial Intelligence (Teknik dan Aplikasinya)*. Yogyakarta: Graha Ilmu.
- Russell, S., & Norvig, P. (2021). *Artificial Intelligence: A Modern Approach* (4th ed.). Hoboken: Pearson.
- Shortliffe, E. H., & Buchanan, B. G. (1975). A model of inexact reasoning in medicine. *Mathematical Biosciences, 23*(3-4), 351-379.
- Hafshah, H., Hadisuwito, A. S., & Khairina, D. M. *Pendeteksi Gangguan Jaringan Lokal Menggunakan Metode Certainty Factor*. https://e-journals.unmul.ac.id/index.php/JIM/article/view/813
- Asnawi, M. F., & Sunarto, Y. Y. *Sistem Pakar Troubleshooting Jaringan Komputer Menggunakan Metode Certainty Factor (CF)*. Jurnal Device, 11(2), 39-47. https://ojs.unsiq.ac.id/index.php/device/article/download/2168/1328
- *Studi Komparatif Metode Inferensi dalam Sistem Pakar untuk Identifikasi Permasalahan Jaringan Komputer*. JATI (Jurnal Mahasiswa Teknik Informatika), 10(2), April 2026. https://ejournal.itn.ac.id/jati/article/view/17226
- Streamlit Inc. *Streamlit documentation*. https://docs.streamlit.io
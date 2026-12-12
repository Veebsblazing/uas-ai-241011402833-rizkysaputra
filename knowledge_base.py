"""
knowledge_base.py
Basis pengetahuan sistem pakar diagnosis masalah WiFi/internet.

PENTING: bobot CF pakar di bawah ini masih CONTOH. Validasi dengan sumber
(jurnal / buku / wawancara teknisi) lalu catat sumbernya untuk Bab II.
"""

# ---------- Gejala (11) ----------
GEJALA = {
    "G01": "Nama WiFi (SSID) tidak muncul di perangkat",
    "G02": "Terhubung ke WiFi, tetapi tidak ada akses internet",
    "G03": "Koneksi internet lambat",
    "G04": "Koneksi sering putus-putus",
    "G05": "Lampu indikator internet/WAN di router mati atau merah",
    "G06": "Sinyal lemah (jauh dari router atau terhalang dinding)",
    "G07": "Muncul 'Limited connectivity' atau gagal mendapat alamat IP",
    "G08": "Lambat terutama saat banyak perangkat terhubung/jam sibuk",
    "G09": "Situs tidak terbuka, tetapi ping ke alamat IP berhasil",
    "G10": "Router panas atau menyala terus berhari-hari",
    "G11": "Hanya satu perangkat yang bermasalah, perangkat lain normal",
}

# ---------- Diagnosis (6) ----------
DIAGNOSIS = {
    "P01": {"nama": "Gangguan ISP / kabel WAN",
            "solusi": "Cek kabel WAN dan lampu indikator, lalu hubungi ISP."},
    "P02": {"nama": "Sinyal lemah / interferensi",
            "solusi": "Dekatkan router, gunakan repeater, atau pindah kanal WiFi."},
    "P03": {"nama": "Bandwidth penuh / terlalu banyak perangkat",
            "solusi": "Batasi perangkat, atur QoS, atau upgrade paket internet."},
    "P04": {"nama": "Masalah DNS",
            "solusi": "Ganti DNS ke 8.8.8.8 atau 1.1.1.1."},
    "P05": {"nama": "Konflik IP / DHCP bermasalah",
            "solusi": "Renew IP, restart DHCP, periksa pengaturan IP statis."},
    "P06": {"nama": "Router overheat / perlu restart / hardware bermasalah",
            "solusi": "Restart router, beri sirkulasi udara, ganti router bila perlu."},
}

# ---------- Aturan (14) ----------
# "if": semua gejala harus ada (AND). "cf": bobot pakar.
ATURAN = [
    {"id": "R01", "if": ["G05", "G02"], "then": "P01", "cf": 0.90},
    {"id": "R02", "if": ["G05"],        "then": "P01", "cf": 0.70},
    {"id": "R03", "if": ["G06", "G03"], "then": "P02", "cf": 0.80},
    {"id": "R04", "if": ["G06", "G04"], "then": "P02", "cf": 0.70},
    {"id": "R05", "if": ["G08", "G03"], "then": "P03", "cf": 0.85},
    {"id": "R06", "if": ["G08"],        "then": "P03", "cf": 0.60},
    {"id": "R07", "if": ["G09", "G02"], "then": "P04", "cf": 0.90},
    {"id": "R08", "if": ["G09"],        "then": "P04", "cf": 0.70},
    {"id": "R09", "if": ["G07", "G11"], "then": "P05", "cf": 0.80},
    {"id": "R10", "if": ["G07"],        "then": "P05", "cf": 0.60},
    {"id": "R11", "if": ["G10", "G04"], "then": "P06", "cf": 0.80},
    {"id": "R12", "if": ["G10", "G03"], "then": "P06", "cf": 0.60},
    {"id": "R13", "if": ["G04", "G01"], "then": "P06", "cf": 0.70},
    {"id": "R14", "if": ["G01", "G06"], "then": "P02", "cf": 0.60},
]

# ---------- Skala keyakinan pengguna ----------
SKALA_KEYAKINAN = {
    "Tidak": 0.0,
    "Sedikit yakin": 0.4,
    "Cukup yakin": 0.6,
    "Yakin": 0.8,
    "Sangat yakin": 1.0,
}

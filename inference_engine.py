"""
inference_engine.py
Mesin inferensi: Forward Chaining + Certainty Factor (CF).

Alur:
  1. Validasi input pengguna.
  2. Forward chaining: cek tiap aturan, aktif jika SEMUA gejala IF terpenuhi.
  3. CF premis      = min(CF_user semua gejala dalam aturan)   (operator AND)
  4. CF aturan      = CF_pakar x CF_premis
  5. CF gabungan    = CF_lama + CF_baru x (1 - CF_lama)        (per diagnosis)
  6. Urutkan diagnosis dari CF tertinggi.
"""
from knowledge_base import GEJALA, DIAGNOSIS, ATURAN


def validasi_input(fakta):
    """fakta: dict {kode_gejala: cf_user}. Kembalikan list pesan error."""
    errors = []
    if not isinstance(fakta, dict) or not fakta:
        return ["Pilih minimal satu gejala."]
    for kode, cf in fakta.items():
        if kode not in GEJALA:
            errors.append(f"Kode gejala tidak dikenal: {kode}")
        elif not isinstance(cf, (int, float)) or not 0 <= cf <= 1:
            errors.append(f"Nilai keyakinan {kode} harus 0 sampai 1.")
    if not errors and all(cf == 0 for cf in fakta.values()):
        errors.append("Semua gejala bernilai 0. Pilih minimal satu gejala.")
    return errors


def gabung_cf(cf_lama, cf_baru):
    """Kombinasi CF untuk dua bukti positif pada diagnosis yang sama."""
    return cf_lama + cf_baru * (1 - cf_lama)


def inferensi(fakta):
    """
    Jalankan forward chaining + CF.
    Mengembalikan dict: aturan_aktif, langkah, hasil.
    """
    errors = validasi_input(fakta)
    if errors:
        return {"error": errors, "aturan_aktif": [], "langkah": [], "hasil": []}

    # hanya gejala dengan CF user > 0 dianggap fakta yang ada
    fakta = {k: v for k, v in fakta.items() if v > 0}

    langkah = []
    aturan_aktif = []
    cf_diagnosis = {}  # {kode_diagnosis: cf_gabungan}

    langkah.append("Fakta awal: " + ", ".join(
        f"{k} (CF user={v})" for k, v in fakta.items()))

    for r in ATURAN:
        # --- Forward chaining: apakah semua premis terpenuhi? ---
        if not all(g in fakta for g in r["if"]):
            continue

        # --- Hitung CF ---
        cf_premis = min(fakta[g] for g in r["if"])
        cf_aturan = round(r["cf"] * cf_premis, 4)

        aturan_aktif.append({
            "id": r["id"], "if": r["if"], "then": r["then"],
            "cf_pakar": r["cf"], "cf_premis": cf_premis, "cf_aturan": cf_aturan,
        })
        langkah.append(
            f"{r['id']} AKTIF: IF {' AND '.join(r['if'])} THEN {r['then']} | "
            f"CF premis=min={cf_premis} | CF aturan={r['cf']} x {cf_premis} = {cf_aturan}")

        # --- Kombinasi CF per diagnosis ---
        d = r["then"]
        if d not in cf_diagnosis:
            cf_diagnosis[d] = cf_aturan
            langkah.append(f"   {d}: CF awal = {cf_aturan}")
        else:
            lama = cf_diagnosis[d]
            baru = lama + cf_aturan * (1 - lama)
            cf_diagnosis[d] = baru
            langkah.append(
                f"   {d}: gabung CF = {lama:.4f} + {cf_aturan} x (1 - {lama:.4f}) = {baru:.4f}")

    hasil = [
        {"kode": d, "nama": DIAGNOSIS[d]["nama"], "solusi": DIAGNOSIS[d]["solusi"],
         "cf": round(cf, 4), "persen": round(cf * 100, 1)}
        for d, cf in sorted(cf_diagnosis.items(), key=lambda x: x[1], reverse=True)
    ]
    if not hasil:
        langkah.append("Tidak ada aturan yang aktif dengan gejala yang dipilih.")

    return {"error": [], "aturan_aktif": aturan_aktif, "langkah": langkah, "hasil": hasil}


def cetak(hasil):
    """Tampilan terminal untuk uji cepat."""
    if hasil["error"]:
        print("ERROR:", *hasil["error"], sep="\n- ")
        return
    print("=== LANGKAH INFERENSI ===")
    for s in hasil["langkah"]:
        print(s)
    print("\n=== HASIL DIAGNOSIS ===")
    if not hasil["hasil"]:
        print("Tidak ada diagnosis yang cocok.")
    for i, h in enumerate(hasil["hasil"], 1):
        print(f"{i}. {h['nama']} ({h['kode']}) - keyakinan {h['persen']}%")
        print(f"   Solusi: {h['solusi']}")


if __name__ == "__main__":
    # Contoh uji: G05 = Yakin (0.8), G02 = Sangat yakin (1.0)
    cetak(inferensi({"G05": 0.8, "G02": 1.0}))
    
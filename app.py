"""
app.py - Antarmuka Streamlit Sistem Pakar Diagnosis Masalah WiFi/Internet
Jalankan dengan:  streamlit run app.py
"""
import streamlit as st
from knowledge_base import GEJALA, DIAGNOSIS, ATURAN, SKALA_KEYAKINAN
from inference_engine import inferensi

st.set_page_config(page_title="Pakar WiFi", page_icon="📶", layout="wide")

PILIHAN = list(SKALA_KEYAKINAN.keys())  # Tidak ... Sangat yakin


def reset_form():
    """Kembalikan semua pilihan ke 'Tidak' dan hapus hasil (tombol Ulangi)."""
    for kode in GEJALA:
        st.session_state[f"in_{kode}"] = "Tidak"
    st.session_state["hasil"] = None


# ---------------- Sidebar ----------------
st.sidebar.title("📶 Pakar WiFi")
menu = st.sidebar.radio("Menu", ["Beranda", "Konsultasi", "Basis Pengetahuan"])
st.sidebar.caption("Prototipe akademik - UAS Kecerdasan Buatan")

# ---------------- Beranda ----------------
if menu == "Beranda":
    st.title("Sistem Pakar Diagnosis Masalah WiFi/Internet")
    st.write(
        "Aplikasi ini mendiagnosis penyebab masalah koneksi WiFi/internet "
        "menggunakan **Forward Chaining** dan **Certainty Factor (CF)**."
    )
    st.subheader("Cara penggunaan")
    st.markdown(
        "1. Buka menu **Konsultasi**.\n"
        "2. Untuk setiap gejala, pilih tingkat keyakinanmu (*Tidak* sampai *Sangat yakin*).\n"
        "3. Klik **Diagnosis** untuk melihat hasil, aturan aktif, dan langkah inferensi.\n"
        "4. Klik **Ulangi** untuk mencoba skenario lain."
    )
    st.subheader("Cara kerja singkat")
    st.markdown(
        "- **Forward chaining**: aturan aktif jika semua gejala pada bagian IF dipilih.\n"
        "- **CF aturan** = CF pakar x CF premis (nilai terkecil dari gejala dalam aturan).\n"
        "- **Gabungan CF** = CF1 + CF2 x (1 - CF1) bila satu diagnosis punya beberapa aturan aktif."
    )
    st.info("Prototipe akademik. Hasil bukan pengganti pemeriksaan teknisi jaringan.")

# ---------------- Konsultasi ----------------
elif menu == "Konsultasi":
    st.title("Konsultasi")

    # nilai awal form
    for kode in GEJALA:
        st.session_state.setdefault(f"in_{kode}", "Tidak")
    st.session_state.setdefault("hasil", None)

    st.write("Pilih tingkat keyakinanmu untuk setiap gejala yang kamu alami.")
    for kode, teks in GEJALA.items():
        st.selectbox(f"{kode} - {teks}", PILIHAN, key=f"in_{kode}")

    col1, col2 = st.columns(2)
    jalankan = col1.button("🔍 Diagnosis", type="primary")
    col2.button("🔄 Ulangi", on_click=reset_form)

    if jalankan:
        fakta = {k: SKALA_KEYAKINAN[st.session_state[f"in_{k}"]] for k in GEJALA}
        st.session_state["hasil"] = inferensi(fakta)

    hasil = st.session_state["hasil"]
    if hasil is not None:
        st.divider()
        if hasil["error"]:
            for e in hasil["error"]:
                st.error(e)
        else:
            st.subheader("Hasil diagnosis")
            if not hasil["hasil"]:
                st.warning("Tidak ada diagnosis yang cocok dengan gejala yang dipilih.")
            for i, h in enumerate(hasil["hasil"], 1):
                st.markdown(f"**{i}. {h['nama']}** ({h['kode']}) - keyakinan **{h['persen']}%**")
                st.progress(min(max(h["cf"], 0.0), 1.0))
                st.caption(f"Solusi: {h['solusi']}")

            st.subheader("Aturan aktif")
            if hasil["aturan_aktif"]:
                tabel = [
                    {
                        "Aturan": a["id"],
                        "IF": " AND ".join(a["if"]),
                        "THEN": a["then"],
                        "CF pakar": a["cf_pakar"],
                        "CF premis (min)": a["cf_premis"],
                        "CF aturan": a["cf_aturan"],
                    }
                    for a in hasil["aturan_aktif"]
                ]
                st.dataframe(tabel, width="stretch")
            else:
                st.write("Tidak ada aturan aktif.")

            with st.expander("Lihat langkah inferensi lengkap"):
                for s in hasil["langkah"]:
                    st.text(s)

# ---------------- Basis Pengetahuan ----------------
else:
    st.title("Basis Pengetahuan")
    st.subheader("Gejala")
    st.dataframe([{"Kode": k, "Gejala": v} for k, v in GEJALA.items()],
                 width="stretch")
    st.subheader("Diagnosis")
    st.dataframe([{"Kode": k, "Diagnosis": v["nama"], "Solusi": v["solusi"]}
                  for k, v in DIAGNOSIS.items()], width="stretch")
    st.subheader("Aturan")
    st.dataframe([{"Aturan": r["id"], "IF": " AND ".join(r["if"]),
                   "THEN": r["then"], "CF pakar": r["cf"]} for r in ATURAN],
                 width="stretch")"""
app.py - Antarmuka Streamlit Sistem Pakar Diagnosis Masalah WiFi/Internet
Jalankan dengan:  streamlit run app.py
"""
import streamlit as st
from knowledge_base import GEJALA, DIAGNOSIS, ATURAN, SKALA_KEYAKINAN
from inference_engine import inferensi

st.set_page_config(page_title="Pakar WiFi", page_icon="📶", layout="wide")

PILIHAN = list(SKALA_KEYAKINAN.keys())  # Tidak ... Sangat yakin


def reset_form():
    """Kembalikan semua pilihan ke 'Tidak' dan hapus hasil (tombol Ulangi)."""
    for kode in GEJALA:
        st.session_state[f"in_{kode}"] = "Tidak"
    st.session_state["hasil"] = None


# ---------------- Sidebar ----------------
st.sidebar.title("📶 Pakar WiFi")
menu = st.sidebar.radio("Menu", ["Beranda", "Konsultasi", "Basis Pengetahuan"])
st.sidebar.caption("Prototipe akademik - UAS Kecerdasan Buatan")

# ---------------- Beranda ----------------
if menu == "Beranda":
    st.title("Sistem Pakar Diagnosis Masalah WiFi/Internet")
    st.write(
        "Aplikasi ini mendiagnosis penyebab masalah koneksi WiFi/internet "
        "menggunakan **Forward Chaining** dan **Certainty Factor (CF)**."
    )
    st.subheader("Cara penggunaan")
    st.markdown(
        "1. Buka menu **Konsultasi**.\n"
        "2. Untuk setiap gejala, pilih tingkat keyakinanmu (*Tidak* sampai *Sangat yakin*).\n"
        "3. Klik **Diagnosis** untuk melihat hasil, aturan aktif, dan langkah inferensi.\n"
        "4. Klik **Ulangi** untuk mencoba skenario lain."
    )
    st.subheader("Cara kerja singkat")
    st.markdown(
        "- **Forward chaining**: aturan aktif jika semua gejala pada bagian IF dipilih.\n"
        "- **CF aturan** = CF pakar x CF premis (nilai terkecil dari gejala dalam aturan).\n"
        "- **Gabungan CF** = CF1 + CF2 x (1 - CF1) bila satu diagnosis punya beberapa aturan aktif."
    )
    st.info("Prototipe akademik. Hasil bukan pengganti pemeriksaan teknisi jaringan.")

# ---------------- Konsultasi ----------------
elif menu == "Konsultasi":
    st.title("Konsultasi")

    # nilai awal form
    for kode in GEJALA:
        st.session_state.setdefault(f"in_{kode}", "Tidak")
    st.session_state.setdefault("hasil", None)

    st.write("Pilih tingkat keyakinanmu untuk setiap gejala yang kamu alami.")
    for kode, teks in GEJALA.items():
        st.selectbox(f"{kode} - {teks}", PILIHAN, key=f"in_{kode}")

    col1, col2 = st.columns(2)
    jalankan = col1.button("🔍 Diagnosis", type="primary")
    col2.button("🔄 Ulangi", on_click=reset_form)

    if jalankan:
        fakta = {k: SKALA_KEYAKINAN[st.session_state[f"in_{k}"]] for k in GEJALA}
        st.session_state["hasil"] = inferensi(fakta)

    hasil = st.session_state["hasil"]
    if hasil is not None:
        st.divider()
        if hasil["error"]:
            for e in hasil["error"]:
                st.error(e)
        else:
            st.subheader("Hasil diagnosis")
            if not hasil["hasil"]:
                st.warning("Tidak ada diagnosis yang cocok dengan gejala yang dipilih.")
            for i, h in enumerate(hasil["hasil"], 1):
                st.markdown(f"**{i}. {h['nama']}** ({h['kode']}) - keyakinan **{h['persen']}%**")
                st.progress(min(max(h["cf"], 0.0), 1.0))
                st.caption(f"Solusi: {h['solusi']}")

            st.subheader("Aturan aktif")
            if hasil["aturan_aktif"]:
                tabel = [
                    {
                        "Aturan": a["id"],
                        "IF": " AND ".join(a["if"]),
                        "THEN": a["then"],
                        "CF pakar": a["cf_pakar"],
                        "CF premis (min)": a["cf_premis"],
                        "CF aturan": a["cf_aturan"],
                    }
                    for a in hasil["aturan_aktif"]
                ]
                st.dataframe(tabel, width="stretch")
            else:
                st.write("Tidak ada aturan aktif.")

            with st.expander("Lihat langkah inferensi lengkap"):
                for s in hasil["langkah"]:
                    st.text(s)

# ---------------- Basis Pengetahuan ----------------
else:
    st.title("Basis Pengetahuan")
    st.subheader("Gejala")
    st.dataframe([{"Kode": k, "Gejala": v} for k, v in GEJALA.items()],
                 width="stretch")
    st.subheader("Diagnosis")
    st.dataframe([{"Kode": k, "Diagnosis": v["nama"], "Solusi": v["solusi"]}
                  for k, v in DIAGNOSIS.items()], width="stretch")
    st.subheader("Aturan")
    st.dataframe([{"Aturan": r["id"], "IF": " AND ".join(r["if"]),
                   "THEN": r["then"], "CF pakar": r["cf"]} for r in ATURAN],
                 width="stretch")
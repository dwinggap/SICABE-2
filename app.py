import streamlit as st
import pandas as pd

# ====================================
# KONFIGURASI HALAMAN
# ====================================
st.set_page_config(
    page_title="Sistem Informasi Akuntansi",
    page_icon="📊",
    layout="wide"
)

# ====================================
# JUDUL
# ====================================
st.title("📊 Sistem Informasi Akuntansi")
st.write("Siklus Akuntansi Sederhana Menggunakan Python & Streamlit")

# ====================================
# SESSION STATE
# ====================================
if "jurnal" not in st.session_state:
    st.session_state.jurnal = []

# ====================================
# VARIABEL AWAL
# ====================================
pendapatan = 0
beban = 0
laba = 0

# ====================================
# INPUT JURNAL UMUM
# ====================================
st.header("1. Jurnal Umum")

col1, col2 = st.columns(2)

with col1:
    tanggal = st.date_input("Tanggal")

    akun = st.text_input("Nama Akun")

with col2:
    posisi = st.selectbox(
        "Posisi",
        ["Debit", "Kredit"]
    )

    nominal = st.number_input(
        "Nominal",
        min_value=0
    )

# ====================================
# TOMBOL TAMBAH JURNAL
# ====================================
if st.button("Tambah Jurnal"):

    if akun == "":
        st.warning("Nama akun harus diisi")
    else:

        data = {
            "Tanggal": tanggal,
            "Akun": akun,
            "Posisi": posisi,
            "Nominal": nominal
        }

        st.session_state.jurnal.append(data)

        st.success("Jurnal berhasil ditambahkan")

# ====================================
# DATAFRAME JURNAL
# ====================================
df = pd.DataFrame(st.session_state.jurnal)

# ====================================
# TAMPILKAN JURNAL UMUM
# ====================================
st.header("2. Data Jurnal Umum")

if df.empty:
    st.info("Belum ada data jurnal")
else:
    st.dataframe(df, use_container_width=True)

# ====================================
# BUKU BESAR
# ====================================
st.header("3. Buku Besar")

if not df.empty:

    buku_besar = df.groupby(
        ["Akun", "Posisi"]
    )["Nominal"].sum().reset_index()

    st.dataframe(
        buku_besar,
        use_container_width=True
    )

# ====================================
# NERACA SALDO
# ====================================
st.header("4. Neraca Saldo")

if not df.empty:

    total_debit = df[
        df["Posisi"] == "Debit"
    ]["Nominal"].sum()

    total_kredit = df[
        df["Posisi"] == "Kredit"
    ]["Nominal"].sum()

    neraca_saldo = pd.DataFrame({
        "Keterangan": [
            "Total Debit",
            "Total Kredit"
        ],
        "Nominal": [
            total_debit,
            total_kredit
        ]
    })

    st.dataframe(
        neraca_saldo,
        use_container_width=True
    )

# ====================================
# LABA RUGI
# ====================================
st.header("5. Laporan Laba Rugi")

if not df.empty:

    pendapatan = df[
        df["Akun"].str.contains(
            "Pendapatan",
            case=False,
            na=False
        )
    ]["Nominal"].sum()

    beban = df[
        df["Akun"].str.contains(
            "Beban",
            case=False,
            na=False
        )
    ]["Nominal"].sum()

    laba = pendapatan - beban

    laba_rugi = pd.DataFrame({
        "Keterangan": [
            "Pendapatan",
            "Beban",
            "Laba Bersih"
        ],
        "Nominal": [
            pendapatan,
            beban,
            laba
        ]
    })

    st.dataframe(
        laba_rugi,
        use_container_width=True
    )

# ====================================
# PERUBAHAN MODAL
# ====================================
st.header("6. Laporan Perubahan Modal")

modal_awal = st.number_input(
    "Masukkan Modal Awal",
    min_value=0
)

prive = st.number_input(
    "Masukkan Prive",
    min_value=0
)

modal_akhir = modal_awal + laba - prive

perubahan_modal = pd.DataFrame({
    "Keterangan": [
        "Modal Awal",
        "Laba Bersih",
        "Prive",
        "Modal Akhir"
    ],
    "Nominal": [
        modal_awal,
        laba,
        prive,
        modal_akhir
    ]
})

st.dataframe(
    perubahan_modal,
    use_container_width=True
)

# ====================================
# NERACA
# ====================================
st.header("7. Neraca")

if not df.empty:

    aset = df[
        df["Akun"].str.contains(
            "Kas|Piutang|Peralatan",
            case=False,
            na=False
        )
    ]["Nominal"].sum()

    kewajiban = df[
        df["Akun"].str.contains(
            "Utang",
            case=False,
            na=False
        )
    ]["Nominal"].sum()

else:
    aset = 0
    kewajiban = 0

ekuitas = modal_akhir

neraca = pd.DataFrame({
    "Keterangan": [
        "Aset",
        "Kewajiban",
        "Ekuitas"
    ],
    "Nominal": [
        aset,
        kewajiban,
        ekuitas
    ]
})

st.dataframe(
    neraca,
    use_container_width=True
)

# ====================================
# JURNAL PENUTUP
# ====================================
st.header("8. Jurnal Penutup")

jurnal_penutup = pd.DataFrame({
    "Akun": [
        "Pendapatan",
        "Ikhtisar Laba Rugi",
        "Ikhtisar Laba Rugi",
        "Beban"
    ],
    "Posisi": [
        "Debit",
        "Kredit",
        "Debit",
        "Kredit"
    ],
    "Nominal": [
        pendapatan,
        pendapatan,
        beban,
        beban
    ]
})

st.dataframe(
    jurnal_penutup,
    use_container_width=True
)

# ====================================
# FOOTER
# ====================================
st.markdown("---")
st.caption("Dibuat menggunakan Python dan Streamlit")
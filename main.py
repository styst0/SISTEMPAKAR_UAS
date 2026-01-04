# ==========================================
# BASIS PENGETAHUAN (KNOWLEDGE BASE)
# ==========================================

# Daftar gejala dikelompokkan per kategori untuk tampilan menu
menu_gejala = {
    "MASALAH KELISTRIKAN & PENGAPIAN": {
        "1": {"kode": "G01", "tanya": "Motor tidak bisa distarter (elektrik mati)"},
        "2": {"kode": "G10", "tanya": "Lampu utama atau sein redup/mati"},
        "3": {"kode": "G06", "tanya": "Mesin mati mendadak saat dikendarai"},
        "4": {"kode": "G11", "tanya": "Knalpot sering menembak-nembak (meledak)"},
        "5": {"kode": "G03", "tanya": "Tarikan gas terasa berat/brebet"}
    },
    "MASALAH BAHAN BAKAR, UDARA & MESIN": {
        "6": {"kode": "G02", "tanya": "Lampu indikator injeksi (MIL) berkedip"},
        "7": {"kode": "G04", "tanya": "Keluar asap hitam dari knalpot"},
        "8": {"kode": "G05", "tanya": "Keluar asap putih pekat dari knalpot"},
        "9": {"kode": "G13", "tanya": "Konsumsi bensin terasa sangat boros"},
        "10": {"kode": "G14", "tanya": "Ada rembesan oli di mesin/lantai"},
        "11": {"kode": "G16", "tanya": "Suhu mesin sangat panas (Overheat)"},
        "12": {"kode": "G20", "tanya": "Motor sering mati saat berhenti (tidak langsam)"},
        "13": {"kode": "G19", "tanya": "Suara knalpot bising/pecah"}
    },
    "MASALAH CVT & PENGGERAK": {
        "14": {"kode": "G07", "tanya": "Bunyi kasar 'tek-tek' di bagian CVT (kiri belakang)"},
        "15": {"kode": "G08", "tanya": "Bunyi dengung dari roda belakang saat jalan"},
        "16": {"kode": "G09", "tanya": "Motor bergetar hebat (gredek) saat awal gas"}
    },
    "MASALAH KAKI-KAKI & PENGEREMAN": {
        "17": {"kode": "G12", "tanya": "Rem terasa blong / handel rem terlalu dalam"},
        "18": {"kode": "G15", "tanya": "Motor terasa oleng saat menikung"},
        "19": {"kode": "G17", "tanya": "Motor terasa jedug/keras di jalan rusak"},
        "20": {"kode": "G18", "tanya": "Setang kemudi terasa berat"}
    }
}

map_input = {}
for kategori in menu_gejala.values():
    for nomor, data in kategori.items():
        map_input[nomor] = data["kode"]

# 20 Aturan (Rules) Diagnosa
aturan = [
    {"gejala": ["G01", "G10"], "kerusakan": "Aki (Battery) Soak", "solusi": "Charge ulang atau ganti aki baru."},
    {"gejala": ["G01"], "kerusakan": "Switch Starter Rusak", "solusi": "Cek tombol starter atau relay bendik."},
    {"gejala": ["G03", "G06", "G11"], "kerusakan": "Busi Mau Mati", "solusi": "Bersihkan atau ganti busi baru."},
    {"gejala": ["G01", "G10", "G06"], "kerusakan": "Sekring (Fuse) Putus", "solusi": "Ganti sekring yang putus (10A/15A)."},
    {"gejala": ["G03", "G04", "G13"], "kerusakan": "Filter Udara Kotor", "solusi": "Ganti filter udara segera."},
    {"gejala": ["G02", "G03", "G06"], "kerusakan": "Injektor Mampet / Fuel Pump Lemah", "solusi": "Servis infus injeksi & cek tekanan bensin."},
    {"gejala": ["G02", "G16"], "kerusakan": "Sensor Suhu (EOT) Bermasalah", "solusi": "Cek kabel sensor atau ganti sensor EOT."},
    {"gejala": ["G20"], "kerusakan": "Setelan Angin / IACV Kotor", "solusi": "Servis throttle body & setting ulang langsam."},
    {"gejala": ["G07", "G13"], "kerusakan": "Roller CVT Peyang", "solusi": "Ganti satu set roller CVT."},
    {"gejala": ["G07", "G09"], "kerusakan": "V-Belt Retak", "solusi": "Segera ganti V-Belt sebelum putus."},
    {"gejala": ["G09"], "kerusakan": "Kampas Kopling Ganda Kotor", "solusi": "Bersihkan debu CVT atau ganti kampas ganda."},
    {"gejala": ["G08"], "kerusakan": "Gear Rasio / Oli Gardan Habis", "solusi": "Ganti oli gardan & cek kebocoran seal rasio."},
    {"gejala": ["G09", "G14"], "kerusakan": "Seal Kruk As Bocor", "solusi": "Ganti seal kruk as agar oli tidak masuk ke CVT."},
    {"gejala": ["G05", "G14"], "kerusakan": "Ring Piston Aus (Mesin Ngebul)", "solusi": "Overhaul (turun mesin) untuk ganti seher."},
    {"gejala": ["G03", "G11"], "kerusakan": "Setelan Klep Renggang", "solusi": "Setel ulang celah klep di bengkel."},
    {"gejala": ["G19"], "kerusakan": "Paking Knalpot Bocor", "solusi": "Ganti paking leher knalpot."},
    {"gejala": ["G12"], "kerusakan": "Kampas Rem Habis", "solusi": "Ganti kampas rem atau buang angin palsu."},
    {"gejala": ["G15"], "kerusakan": "Komstir Kendor / Bearing Roda Oblak", "solusi": "Kencangkan komstir atau ganti laher roda."},
    {"gejala": ["G17"], "kerusakan": "Shockbreaker Mati", "solusi": "Service shock depan atau ganti shock belakang."},
    {"gejala": ["G18"], "kerusakan": "Tekanan Ban Kurang", "solusi": "Isi angin ban atau cek kebocoran ban."}
]

# ==========================================
# MESIN INFERENSI (INFERENCE ENGINE)

def tampilkan_menu():
    print("\n" + "="*60)
    print("        MENU GEJALA KERUSAKAN MOTOR MATIC")
    print("="*60)
    for kategori, daftar in menu_gejala.items():
        print(f"\n[ {kategori} ]")
        for nomor, data in daftar.items():
            print(f" {nomor:2}. {data['tanya']}")
    print("\n" + "="*60)

def diagnosa():
    tampilkan_menu()
    print("Pilih nomor gejala yang dialami (Gunakan koma sebagai pemisah).")
    print("Contoh: 1, 2, 5")
    
    pilihan = input("\nMasukkan nomor gejala: ")
    
    # Parsing input user
    try:
        # Menghilangkan spasi, memisahkan berdasarkan koma, dan mengambil list nomor unik
        nomor_pilihan = list(set([n.strip() for n in pilihan.split(",") if n.strip() != ""]))
        
        # Mengubah nomor menjadi kode gejala (G01, G02, dst)
        gejala_user = []
        for n in nomor_pilihan:
            if n in map_input:
                gejala_user.append(map_input[n])
            else:
                print(f"(!) Nomor {n} tidak ada dalam daftar dan akan diabaikan.")
                
    except Exception:
        print("[ERROR] Format input salah!")
        return

    print("\n" + "-"*50)
    print(f"Menganalisa {len(gejala_user)} gejala: {', '.join(gejala_user)}")
    print("-" * 50)

    # Validasi Input Masuk Akal
    if not gejala_user:
        print("[GAGAL] Anda tidak memilih gejala apapun.")
        return
    elif len(gejala_user) > 6:
        print("[PERINGATAN] INPUT TIDAK MASUK AKAL!")
        print("Alasan: Gejala yang dipilih terlalu banyak secara bersamaan.")
        print("Saran : Pilih 1-3 gejala yang paling dominan dirasakan.")
        return

    # Proses Matching Rule
    hasil_ditemukan = False
    for rule in aturan:
        if set(rule["gejala"]).issubset(set(gejala_user)):
            print(f"HASIL DIAGNOSA : {rule['kerusakan']}")
            print(f"SOLUSI PERBAIKAN: {rule['solusi']}")
            print("-" * 50)
            hasil_ditemukan = True
            
    if not hasil_ditemukan:
        print("Hasil: Kerusakan tidak spesifik dalam basis pengetahuan.")
        print("Saran: Segera lakukan pemeriksaan manual di bengkel resmi.")


if __name__ == "__main__":
    while True:
        diagnosa()
        ulang = input("\nApakah ingin mendiagnosa lagi? (y/t): ").lower()
        if ulang != 'y':
            print("\nTerima kasih! Semoga informasi ini bermanfaat.")
            break
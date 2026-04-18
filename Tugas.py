import tkinter as tk


GEJALA = {
    "G1": "Nafas abnormal",
    "G2": "Suara serak",
    "G3": "Perubahan kulit",
    "G4": "Telinga penuh",
    "G5": "Nyeri saat bicara atau menelan",
    "G6": "Nyeri tenggorokan",
    "G7": "Nyeri leher",
    "G8": "Pendarahan hidung",
    "G9": "Telinga berdenging",
    "G10": "Air liur menetes",
    "G11": "Perubahan suara",
    "G12": "Sakit kepala",
    "G13": "Nyeri pinggir hidung",
    "G14": "Serangan vertigo",
    "G15": "Getah bening",
    "G16": "Leher bengkak",
    "G17": "Hidung tersumbat",
    "G18": "Infeksi sinus",
    "G19": "Berat badan turun",
    "G20": "Nyeri telinga",
    "G21": "Selaput lendir merah",
    "G22": "Benjolan leher",
    "G23": "Tubuh tak seimbang",
    "G24": "Bola mata bergerak",
    "G25": "Nyeri wajah",
    "G26": "Dahi sakit",
    "G27": "Batuk",
    "G28": "Tumbuh di mulut",
    "G29": "Benjolan di leher",
    "G30": "Nyeri antara mata",
    "G31": "Radang gendang telinga",
    "G32": "Tenggorokan gatal",
    "G33": "Hidung meler",
    "G34": "Tuli",
    "G35": "Mual muntah",
    "G36": "Letih lesu",
    "G37": "Demam",
}


DATABASE_PENYAKIT = {
    "Tonsilitis": ["G37", "G12", "G5", "G27", "G6", "G21"],
    "Sinusitis Maksilaris": ["G37", "G12", "G27", "G17", "G33", "G36", "G29"],
    "Sinusitis Frontalis": ["G37", "G12", "G27", "G17", "G33", "G36", "G21", "G26"],
    "Sinusitis Etmoidalis": ["G37", "G12", "G27", "G17", "G33", "G36", "G21", "G30", "G13", "G26"],
    "Sinusitis Sfenoidalis": ["G37", "G12", "G27", "G17", "G33", "G36", "G29", "G7"],
    "Abses Peritonsiler": ["G37", "G12", "G6", "G15", "G2", "G29", "G10"],
    "Faringitis": ["G37", "G5", "G6", "G7", "G15"],
    "Kanker Laring": ["G5", "G27", "G6", "G15", "G2", "G19", "G1"],
    "Deviasi Septum": ["G37", "G17", "G20", "G8", "G18", "G25"],
    "Laringitis": ["G37", "G5", "G15", "G16", "G32"],
    "Kanker Leher & Kepala": ["G5", "G22", "G8", "G28", "G3", "G11"],
    "Otitis Media Akut": ["G37", "G20", "G35", "G31"],
    "Contact Ulcers": ["G5", "G2"],
    "Abses Parafaringeal": ["G5", "G16"],
    "Barotitis Media": ["G12", "G20"],
    "Kanker Nasofaring": ["G17", "G8"],
    "Kanker Tonsil": ["G6", "G29"],
    "Neuronitis Vestibularis": ["G35", "G24"],
    "Meniere": ["G20", "G35", "G14", "G4"],
    "Tumor Syaraf Pendengaran": ["G12", "G34", "G23"],
    "Kanker Leher Metastatik": ["G29"],
    "Osteosklerosis": ["G34", "G9"],
    "Vertigo Postural": ["G24"],
}


def urutkan_kode(kode):
    return int(kode[1:])


def format_gejala(kode_list):
    return [f"{kode} - {GEJALA[kode]}" for kode in sorted(kode_list, key=urutkan_kode)]


def analisa_penyakit(gejala_terpilih):
    gejala_set = set(gejala_terpilih)
    cocok_penuh = []
    kandidat = []

    for penyakit, aturan in DATABASE_PENYAKIT.items():
        aturan_set = set(aturan)
        gejala_cocok = sorted(aturan_set & gejala_set, key=urutkan_kode)
        if not gejala_cocok:
            continue

        gejala_kurang = sorted(aturan_set - gejala_set, key=urutkan_kode)
        skor = len(gejala_cocok) / len(aturan_set)
        data = {
            "penyakit": penyakit,
            "aturan": sorted(aturan_set, key=urutkan_kode),
            "gejala_cocok": gejala_cocok,
            "gejala_kurang": gejala_kurang,
            "skor": skor,
        }

        if aturan_set.issubset(gejala_set):
            cocok_penuh.append(data)
        else:
            kandidat.append(data)

    cocok_penuh.sort(key=lambda item: (-len(item["aturan"]), item["penyakit"]))
    kandidat.sort(
        key=lambda item: (
            -item["skor"],
            -len(item["gejala_cocok"]),
            len(item["gejala_kurang"]),
            item["penyakit"],
        )
    )

    return cocok_penuh, kandidat[:3]


def buat_laporan(gejala_terpilih):
    laporan = ["HASIL DIAGNOSA PENYAKIT THT", ""]

    if not gejala_terpilih:
        laporan.append("Belum ada gejala yang dipilih.")
        return "\n".join(laporan)

    laporan.append("Gejala yang dipilih:")
    for item in format_gejala(gejala_terpilih):
        laporan.append(f"- {item}")

    cocok_penuh, kandidat = analisa_penyakit(gejala_terpilih)
    laporan.append("")

    if cocok_penuh:
        laporan.append("Diagnosis yang memenuhi aturan:")
        for index, item in enumerate(cocok_penuh, start=1):
            laporan.append(f"{index}. {item['penyakit']}")
            for gejala in format_gejala(item["aturan"]):
                laporan.append(f"   - {gejala}")
            laporan.append("")

        if kandidat:
            laporan.append("Kemungkinan lain yang paling dekat:")
            for index, item in enumerate(kandidat, start=1):
                persen = round(item["skor"] * 100, 2)
                laporan.append(f"{index}. {item['penyakit']} ({persen}%)")
                laporan.append("   Gejala cocok:")
                for gejala in format_gejala(item["gejala_cocok"]):
                    laporan.append(f"   - {gejala}")
                laporan.append("   Gejala yang belum terpenuhi:")
                for gejala in format_gejala(item["gejala_kurang"]):
                    laporan.append(f"   - {gejala}")
                laporan.append("")
    else:
        laporan.append("Belum ada aturan yang terpenuhi sepenuhnya.")
        laporan.append("Kemungkinan penyakit terdekat:")
        for index, item in enumerate(kandidat, start=1):
            persen = round(item["skor"] * 100, 2)
            laporan.append(f"{index}. {item['penyakit']} ({persen}%)")
            laporan.append("   Gejala cocok:")
            for gejala in format_gejala(item["gejala_cocok"]):
                laporan.append(f"   - {gejala}")
            laporan.append("   Gejala yang belum terpenuhi:")
            for gejala in format_gejala(item["gejala_kurang"]):
                laporan.append(f"   - {gejala}")
            laporan.append("")

        if not kandidat:
            laporan.append("Sistem belum menemukan pola yang mendekati dari aturan.")

    return "\n".join(laporan).strip()


class AplikasiPakarTHT:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Diagnosa Penyakit THT")
        self.root.geometry("760x620")
        self.root.configure(bg="#eef3f7")
        self.root.resizable(False, False)

        self.semua_gejala = list(GEJALA.items())
        self.gejala_terpilih = []
        self.index_pertanyaan = 0

        self.label_judul = tk.Label(
            root,
            text="Sistem Pakar Diagnosa Penyakit THT",
            font=("Arial", 18, "bold"),
            bg="#eef3f7",
            fg="#12324a",
        )
        self.label_judul.pack(pady=(20, 8))

        self.label_subjudul = tk.Label(
            root,
            font=("Arial", 10),
            bg="#eef3f7",
            fg="#4d6477",
        )
        self.label_subjudul.pack()

        self.kartu = tk.Frame(root, bg="white", bd=1, relief="solid", padx=24, pady=22)
        self.kartu.pack(padx=24, pady=24, fill="both", expand=True)

        self.label_progress = tk.Label(
            self.kartu,
            text="Siap memulai diagnosa",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#1f4f6d",
        )
        self.label_progress.pack(anchor="w")

        self.label_tanya = tk.Label(
            self.kartu,
            text=(
                "Klik tombol mulai untuk menjawab 37 pertanyaan gejala. "
                "Setelah selesai, sistem akan menampilkan hasil diagnosis "
            ),
            font=("Arial", 13),
            bg="white",
            fg="#20303c",
            justify="left",
            wraplength=650,
            pady=18,
        )
        self.label_tanya.pack(anchor="w")

        self.btn_mulai = tk.Button(
            self.kartu,
            text="Mulai Diagnosa",
            font=("Arial", 11, "bold"),
            bg="#1479c9",
            fg="white",
            activebackground="#0f63a4",
            activeforeground="white",
            padx=20,
            pady=10,
            bd=0,
            command=self.mulai_diagnosa,
        )
        self.btn_mulai.pack(anchor="w", pady=(0, 18))

        self.frame_jawaban = tk.Frame(self.kartu, bg="white")
        self.btn_ya = tk.Button(
            self.frame_jawaban,
            text="YA",
            width=12,
            font=("Arial", 11, "bold"),
            bg="#1f9d55",
            fg="white",
            activebackground="#177a42",
            activeforeground="white",
            bd=0,
            pady=8,
            command=lambda: self.jawab(True),
        )
        self.btn_ya.pack(side=tk.LEFT, padx=(0, 14))

        self.btn_tidak = tk.Button(
            self.frame_jawaban,
            text="TIDAK",
            width=12,
            font=("Arial", 11, "bold"),
            bg="#c2410c",
            fg="white",
            activebackground="#9a3309",
            activeforeground="white",
            bd=0,
            pady=8,
            command=lambda: self.jawab(False),
        )
        self.btn_tidak.pack(side=tk.LEFT)

        self.area_hasil = tk.Text(
            self.kartu,
            height=22,
            width=82,
            wrap="word",
            font=("Consolas", 10),
            bg="#f7fafc",
            fg="#1f2933",
            bd=1,
            relief="solid",
            padx=12,
            pady=12,
        )

        self.frame_aksi = tk.Frame(self.kartu, bg="white")
        self.btn_ulang = tk.Button(
            self.frame_aksi,
            text="Ulangi Diagnosa",
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            bd=0,
            padx=18,
            pady=8,
            command=self.reset_aplikasi,
        )
        self.btn_ulang.pack(side=tk.LEFT, padx=(0, 12))

        self.btn_keluar = tk.Button(
            self.frame_aksi,
            text="Keluar",
            font=("Arial", 10, "bold"),
            bg="#475569",
            fg="white",
            activebackground="#334155",
            activeforeground="white",
            bd=0,
            padx=18,
            pady=8,
            command=self.root.destroy,
        )
        self.btn_keluar.pack(side=tk.LEFT)

    def mulai_diagnosa(self):
        self.btn_mulai.pack_forget()
        self.frame_jawaban.pack(anchor="w", pady=(0, 18))
        self.tampilkan_pertanyaan()

    def tampilkan_pertanyaan(self):
        if self.index_pertanyaan >= len(self.semua_gejala):
            self.tampilkan_hasil()
            return

        kode, deskripsi = self.semua_gejala[self.index_pertanyaan]
        nomor = self.index_pertanyaan + 1
        total = len(self.semua_gejala)

        self.label_progress.config(text=f"Pertanyaan {nomor} dari {total}")
        self.label_tanya.config(text=f"Apakah pasien mengalami {kode} - {deskripsi.lower()}?")

    def jawab(self, ya):
        kode = self.semua_gejala[self.index_pertanyaan][0]
        if ya:
            self.gejala_terpilih.append(kode)

        self.index_pertanyaan += 1
        self.tampilkan_pertanyaan()

    def tampilkan_hasil(self):
        self.frame_jawaban.pack_forget()
        self.label_progress.config(text="Analisa selesai")
        self.label_tanya.config(
            text="Berikut hasil diagnosa berdasarkan gejala yang dipilih."
        )

        laporan = buat_laporan(self.gejala_terpilih)
        self.area_hasil.delete("1.0", tk.END)
        self.area_hasil.insert(tk.END, laporan)
        self.area_hasil.config(state="disabled")
        self.area_hasil.pack(fill="both", expand=True, pady=(0, 18))
        self.frame_aksi.pack(anchor="w")

    def reset_aplikasi(self):
        self.gejala_terpilih = []
        self.index_pertanyaan = 0

        self.area_hasil.config(state="normal")
        self.area_hasil.delete("1.0", tk.END)
        self.area_hasil.pack_forget()
        self.frame_aksi.pack_forget()
        self.frame_jawaban.pack_forget()

        self.label_progress.config(text="Siap memulai diagnosa")
        self.label_tanya.config(
            text=(
                "Klik tombol mulai untuk menjawab 37 pertanyaan gejala. "
                "Setelah selesai, sistem akan menampilkan hasil diagnosis "
            )
        )
        self.btn_mulai.pack(anchor="w", pady=(0, 18))


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiPakarTHT(root)
    root.mainloop()

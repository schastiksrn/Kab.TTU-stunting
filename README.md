<div align="center">

  <h1>Di Mana Posisi TTU?</h1>
  <p><strong>Analisis Perbandingan Stunting Balita dan Faktor Terkait di Kabupaten/Kota NTT</strong></p>

  <p align="center">
    <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.12">
    <img src="https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat-square&logo=jupyter&logoColor=white" alt="Jupyter Notebook">
    <img src="https://img.shields.io/badge/Status-Portfolio-success?style=flat-square" alt="Status">
    <img src="https://img.shields.io/badge/Data-BPS%20NTT%20%26%20Kemenkes-1f77b4?style=flat-square" alt="Data">
  </p>

  <p align="center">
    Proyek analisis data tentang prevalensi stunting balita di 22 kabupaten/kota Provinsi Nusa Tenggara Timur (NTT), dengan fokus pada posisi <strong>Kabupaten Timor Tengah Utara (TTU)</strong> dibanding daerah lain, serta faktor-faktor yang terkait.
  </p>
</div>

## Tech Stack

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Jupyter](https://img.shields.io/badge/jupyter-%23F37626.svg?style=for-the-badge&logo=jupyter&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/numpy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white)
![SciPy](https://img.shields.io/badge/scipy-%230C55A5.svg?style=for-the-badge&logo=scipy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-%23ffffff.svg?style=for-the-badge&logo=Matplotlib&logoColor=black)
![Git](https://img.shields.io/badge/git-%23F05033.svg?style=for-the-badge&logo=git&logoColor=white)

Ringkasan satu halaman: [`reports/ringkasan_1_halaman.md`](reports/ringkasan_1_halaman.md).

## Pertanyaan Penelitian

1. Di mana posisi TTU dalam prevalensi stunting balita dibanding kabupaten/kota lain di NTT?
2. Kabupaten/kota mana yang termasuk kategori risiko tinggi / sedang / rendah?
3. Faktor apa saja yang berhubungan dengan prevalensi stunting antar kabupaten/kota di NTT?

### Jawaban Singkat

1. **Posisi TTU: konsisten 3 besar tertinggi.** SSGI 2021: 46,7% (peringkat 2 dari 22; NTT 37,8%); SSGI 2024: 47,3% (3 dari 21; NTT 37,0%); e-PPGBM: 24,41% (2/22, 2022), 25,87% (2/22, 2024), 30,01% (3/22, 2025). TTU tidak pernah peringkat 1 karena TTS selalu di atas. Rincian: Notebook 05, 06, 10, 11.
2. **Kategori risiko (ambang WHO/UNICEF de Onis et al., 2019: <20% rendah, 20-<30% sedang, >=30% tinggi).** e-PPGBM 2025 (22 kab/kota): tinggi 3 (TTS 41,36; Sumba Barat Daya 38,50; TTU 30,01), sedang 5 (Belu, Malaka, Sumba Barat, Alor, Sabu Raijua), rendah 14. SSGI 2024 (21 kab/kota): tinggi 17, sedang 4 (Kota Kupang, Lembata, Nagekeo, Ngada), rendah 0. Kategori bergantung sumber data: e-PPGBM 2025 vs SSGI 2024 hanya 3/21 kab/kota yang sama kategori (kappa -0,01). Rincian: Notebook 10.
3. **Faktor: bergantung sumber data; hanya sanitasi layak yang konsisten setelah saling dikontrol.** e-PPGBM 2025: hanya underweight yang lolos q_BH < 0,05 (sebagian mekanis). SSGI 2021 (q < 0,05): IPM, air minum layak, sanitasi layak, KB (arah +), kemiskinan. SSGI 2024 (q < 0,05): IPM, dokter, sanitasi layak. Setelah dikontrol (Notebook 09): sanitasi layak -3,68 poin per +1 SD (p 0,025; replikasi 2021 -3,78, p 0,016); IPM, kemiskinan, dokter tidak robust; daya prediksi lemah (R2_LOO 0,04-0,10; negatif untuk M2/M4). Faktor HPK per kab/kota tidak tersedia di sumber publik. Rincian: Notebook 05, 06, 07, 09.

## Dokumen Sumber (`references/`)

| File | Isi |
|---|---|
| `ssgi_2021_kabkota.pdf` | Buku Saku SSGI 2021 (Kemenkes). Stunting/wasting/underweight per kab/kota, termasuk NTT (hlm. 82, 117, 152). |
| `ssgi_2022_buku_saku.pdf` | Buku Saku SSGI 2022 (Kemenkes). 33 provinsi, 486 kab/kota; NTT tidak termasuk. |
| `ssgi_2024_dalam_angka.pdf` | SSGI 2024 Dalam Angka (Kemenkes). TB/U, BB/U, BB/TB per kab/kota (NTT: Tabel 4.61 TB/U, 4.25 BB/U, 4.97 BB/TB); determinan level provinsi. |
| `ntt_dalam_angka_2023.pdf` | BPS NTT. Tabel 4.2.19: balita stunting per kab/kota 2022 (e-PPGBM); Tabel 4.3.8 sanitasi layak, 4.3.9 air minum layak, 4.6.2 kemiskinan, 4.6.5 IPM, 4.2.10 jaminan kesehatan, 4.1.19 pendidikan, 4.2.14 KB. |
| `ntt_dalam_angka_2024.pdf` | BPS NTT. Tabel 4.2.21: balita stunting per kab/kota 2023; tabel faktor yang sama (4.6.2 hlm. 388, 4.6.5 hlm. 393, 4.2.11 hlm. 310-311, 4.1.22 hlm. 283-284, 4.2.4 hlm. 299). |
| `ntt_dalam_angka_2025.pdf` | BPS NTT. Tabel 4.2.21: balita stunting per kab/kota 2024; tabel faktor yang sama (4.6.2 hlm. 394, 4.6.5 hlm. 399, 4.2.11 hlm. 306-307, 4.1.23 hlm. 279-280, 4.2.4 hlm. 295). |
| `ntt_dalam_angka_2026.pdf` | BPS NTT. Tabel 4.2.22: balita stunting per kab/kota 2025; tabel faktor yang sama (4.6.2 hlm. 420, 4.6.5 hlm. 425, 4.2.3 imunisasi hlm. 317, 4.2.12 jaminan kesehatan hlm. 332-333, 4.1.23 pendidikan hlm. 304-305, 4.2.5 KB hlm. 321, 4.3.2 sumber air minum hlm. 354-356, 4.3.4 fasilitas BAB hlm. 358). Tabel HPK: 4.2.2 penolong persalinan hlm. 316, 4.2.21 kelahiran/kematian hlm. 345-346, 4.2.23 wasting hlm. 349-350, 4.2.24 underweight hlm. 351-352; 4.2.14 ibu hamil K1/K4/KEK/Fe hanya level provinsi. |
| `de_onis_2019_prevalence_thresholds.pdf` | de Onis et al. (2019), Public Health Nutrition 22(1):175-179, DOI 10.1017/S1368980018002434. Ambang prevalensi stunting WHO/UNICEF: very low <2,5%; low 2,5-<10%; medium 10-<20%; high 20-<30%; very high >=30%. |

## Data Siap Pakai (`data/processed/`)

| File | Isi | Cakupan |
|---|---|---|
| `stunting_ntt_ssgi_2021.csv` | Prevalensi stunting (%) SSGI 2021 | 22 kab/kota |
| `stunting_ntt_ssgi_2024.csv` | Sangat pendek, pendek, normal (%), CI 95%, n sampel, stunting (%) SSGI 2024 | 21 kab/kota (Malaka belum ditampilkan) |
| `stunting_ntt_eppgbm_2022_2025.csv` | Hitungan sangat pendek/pendek/normal/tinggi, total, persentase tercetak dan hasil hitung (e-PPGBM Dinkes NTT via BPS NTT) | 22 kab/kota x 4 tahun |
| `stunting_ntt_provinsi.csv` | Ringkasan level provinsi NTT dari semua sumber | 2021-2025 |
| `kemiskinan_ntt_kabkota_2021_2025.csv` | Garis kemiskinan (Rp/kapita/bulan), jumlah penduduk miskin (ribu jiwa), persentase penduduk miskin (Susenas, BPS NTT Tabel 4.6.2) | 22 kab/kota x 5 tahun |
| `sanitasi_layak_ntt_kabkota_2018_2025.csv` | Persentase rumah tangga dengan akses sanitasi layak (Tabel 4.3.8) | 22 kab/kota x 8 tahun |
| `air_minum_layak_ntt_kabkota_2018_2025.csv` | Persentase rumah tangga dengan akses air minum layak (Tabel 4.3.9) | 22 kab/kota x 8 tahun |
| `ipm_ntt_kabkota_2020_2025.csv` | Indeks Pembangunan Manusia (Tabel 4.6.5) | 22 kab/kota x 6 tahun |
| `imunisasi_dasar_lengkap_ntt_kabkota_2023_2025.csv` | Persentase anak umur 12-23 bulan dengan imunisasi dasar lengkap (Tabel 4.2.3) | 22 kab/kota x 3 tahun |
| `jaminan_kesehatan_ntt_kabkota_2021_2025.csv` | Kepemilikan jaminan kesehatan per jenis: BPJS PBI, BPJS non-PBI, Jamkesda, asuransi swasta, perusahaan/kantor, tidak punya (Tabel 4.2.10/4.2.11/4.2.12) | 22 kab/kota x 5 tahun |
| `pendidikan_tertinggi_ntt_kabkota_2022_2025.csv` | Persentase penduduk 10+ menurut pendidikan tertinggi yang ditamatkan (Tabel 4.1.19/4.1.22/4.1.23) | 22 kab/kota x 4 tahun |
| `kb_peserta_aktif_ntt_kabkota_2019_2024.csv` | Persentase PUS umur 15-49 yang sedang memakai alat KB/cara tradisional (Tabel 4.2.4/4.2.5) | 22 kab/kota x 6 tahun |
| `air_bersih_bab_ntt_kabkota_2025.csv` | Rincian sumber air minum utama dan fasilitas BAB (Tabel 4.3.2, 4.3.4) | 22 kab/kota, 2025 |
| `penolong_persalinan_ntt_kabkota_2021_2025.csv` | Penolong persalinan terakhir: dokter, bidan, tenaga kesehatan lain (%) (Tabel 4.2.2) | 22 kab/kota x 5 tahun |
| `kelahiran_kematian_ntt_kabkota_2021_2025.csv` | Hitungan kelahiran (lahir hidup, lahir mati, total) dan kematian (bayi, anak balita, balita, ibu maternal) (Tabel 4.2.18/4.2.20/4.2.21) | 22 kab/kota x 5 tahun |
| `gizi_balita_ntt_kabkota_2022_2025.csv` | Underweight (2022-2025) dan wasting (2025): jumlah dan persentase (e-PPGBM, Tabel 4.2.21/4.2.23/4.2.24) | 22 kab/kota x 4 tahun |
| `ssgi_2021_gizi_ntt_kabkota.csv` | Total wasting (BB/TB) dan total underweight (BB/U) SSGI 2021 (grafik hlm. 117, 152) | 22 kab/kota, 2021 |
| `ssgi_2024_gizi_ntt_kabkota.csv` | SSGI 2024 BB/U (Tabel 4.25) dan BB/TB (Tabel 4.97): severely, moderate, normal, risiko, total, n sampel | 21 kab/kota (tanpa Malaka), 2024 |
| `hpk_provinsi_ntt_semua_edisi.csv` | Jumlah ibu hamil, K1, K4, K6, KEK, tablet Fe level provinsi dari edisi 2024, 2025, 2026 (Tabel 4.2.13/4.2.14) | provinsi, 2020-2025 |
| `hpk_provinsi_ntt_2021_2025.csv` | Seri edisi terbaru (2026) K1, K4, K6, KEK, Fe level provinsi | provinsi, 2021-2025 |
| `asi_eksklusif_ntt_provinsi_2022_2024.csv` | Cakupan bayi ASI eksklusif level provinsi (Dinas Kesehatan NTT via Satu Data NTT) | provinsi, 2022-2024 |
| `kategori_risiko_stunting_ntt.csv` | Prevalensi stunting e-PPGBM 2022-2025 + SSGI 2021/2024 per kab/kota, kategori risiko 3 tingkat (rendah/sedang/tinggi) dan label WHO 5 tingkat (ambang de Onis et al., 2019) | 22 kab/kota |
| `peringkat_ttu_lintas_indikator.csv` | Nilai, peringkat (1 = paling berisiko), dan persentil risiko TTU pada 13 outcome gizi + 10 faktor 2024 | TTU, 2021-2025 |

Kolom persentase e-PPGBM: pakai `persentase_hitung` (dihitung dari jumlah) karena `persentase_tercetak` punya beberapa salah salin (lihat catatan kualitas data).

Catatan sanitasi/air minum: "sanitasi layak" memakai konsep sesuai surat Bappenas No. 661/Dt.2.4/01/2019 (catatan tabel edisi 2026); semua tahun 2018-2025 diambil dari tabel yang sama sehingga seri di dalam CSV konsisten. Semua angka faktor berasal dari Susenas (BPS) yang dipublikasikan lewat NTT Dalam Angka.

## Catatan Kualitas Data

- SSGI 2022 tidak mencakup NTT (33 provinsi, 486 kab/kota).
- SSGI 2024 belum menampilkan Malaka (21 dari 22 kab/kota).
- e-PPGBM (pencatatan posyandu) tidak sebanding langsung dengan SSGI (survei); mis. TTU 2024: SSGI 47,3% vs e-PPGBM 25,9%.
- NTT Dalam Angka 2025 (data 2024): persentase tercetak Kota Kupang (17,20) dan NTT (15,20) adalah nilai lama 2023; nilai hitung dari jumlah adalah 18,78 dan 16,92 (angka 18,80 dan 16,90 muncul di baris nyasar tabel).
- Data 2025: total tercetak Rote Ndao, Sumba Tengah, Sumba Barat Daya masing-masing 1 lebih kecil dari jumlah komponennya.
- Data 2023: kolom Tinggi untuk Sabu Raijua tercetak "–" dan diperlakukan 0.
- NTT Dalam Angka 2023 (data 2022): label baris kabupaten di PDF bergeser satu; ekstraksi memakai urutan baris numerik dan sudah dicocokkan dengan kolom persentase.
- Tabel faktor: tiap tahun diambil dari edisi terbaru yang memuatnya; tahun yang muncul di dua edisi dicek dan identik (sanitasi & air minum 132 baris overlap, kemiskinan 66 baris per kolom, selisih maksimum 0).
- Jumlah penduduk miskin 22 kab/kota vs total NTT tercetak: selisih +0,01 s.d. +0,02 ribu jiwa (pembulatan).
- Persentase penduduk miskin dihitung BPS dari jumlah miskin / total penduduk; karena itu tidak sama persis dengan rasio `jumlah_penduduk_miskin_ribu` terhadap penduduk kab/kota (penduduk kab/kota tidak diekstrak).
- `persentase_penduduk_miskin` 2025 TTU 20,17% (peringkat 12 dari 22 tertinggi); sanitasi layak 84,31% (peringkat 10 dari 22 terendah); air minum layak 94,49% (peringkat 16 dari 22 terendah).
- IPM: nilai 2020-2022 di edisi 2023 berbeda dari edisi 2024-2026 (rata-rata 2,2 poin, maks 3,82) - seri lama vs baru. CSV memakai 2020-2025 dari edisi 2024-2026 (saling konsisten); 2017-2019 hanya ada di edisi 2023 dan tidak dimasukkan.
- Jaminan kesehatan: blok BPJS non-PBI di edisi 2025 identik dengan nilai edisi 2024 untuk tahun sebelumnya (22/22 kab/kota untuk 2023 dan 2024) -> blok itu dibuang; 2023 diambil dari edisi 2024, 2024 dari edisi 2026. Kolom `tidak_punya_jaminan_pct` hanya tersedia 2024-2025.
- Jaminan kesehatan: jumlah semua jenis jaminan bisa >100% untuk beberapa kab/kota (mis. Sabu Raijua 2025); jangan menjumlahkan kolom jenis menjadi "punya jaminan", pakai `tidak_punya_jaminan_pct`.
- Sel `–` diperlakukan 0 dan `NA` sebagai kosong. `diploma_i_ii_pct` kosong untuk 14 kab/kota (2025). Tabel sumber air minum & fasilitas BAB hanya 2025; sel NA/kosong dihitung 0, jumlah kategori 98,3-100%.
- Pernikahan dini per kab/kota tidak tersedia di NTT Dalam Angka edisi 2023-2026 (hanya status perkawinan level provinsi, Tabel 3.1.3).
- Faktor 1.000 HPK: penolong persalinan identik antar edisi (196 sel overlap, 0 beda); `nakes_lain_pct` kosong 9 sel (Malaka & Nagekeo 2023; 7 kab/kota 2025).
- Kelahiran 2022 direvisi: edisi 2023 vs 2024 beda untuk semua 22 kab/kota pada `lahir_hidup` dan `total_kelahiran` (NTT 120.362 vs 89.564; TTU 10.404 vs 4.622) -> CSV pakai edisi terbaru (2024). Edisi 2025 tidak memuat kolom kematian ibu maternal, tetapi 2023-2024 terisi dari edisi 2024 & 2026.
- Underweight 2022 (1 desimal) - 2025; wasting hanya 2025 (edisi 2026). Persentase wasting = jumlah wasting / total balita ukur e-PPGBM (selisih maks 0,02 poin). Persentase underweight tercetak beda maks 0,12 poin dari hitungan komponen.
- Kunjungan ibu hamil K1/K4/K6, KEK, tablet Fe (Tabel 4.2.14) hanya level provinsi; ASI eksklusif tidak ada di NTT Dalam Angka.
- Gizi SSGI: SSGI 2021 hanya total wasting (hlm. 117) dan total underweight (hlm. 152) per kab/kota (rata-rata provinsi tercetak 10,1% dan 29,3%). SSGI 2024 (Tabel 4.25 BB/U, 4.97 BB/TB) 21 kab/kota tanpa Malaka; jumlah komponen tiap tabel 100% (selisih pembulatan maks 0,1 poin). n sampel BB/U, BB/TB, dan TB/U berbeda sedikit (maks 16) karena pengukuran tidak selalu lengkap.
- HPK provinsi: edisi 2024 (Tabel 4.2.13, 2020-2023) merevisi angka 2021-2023 dibanding edisi 2025/2026 (mis. jumlah ibu hamil 2021: 130.646 vs 130.427; K1 2022: 99.868 vs 96.665; Fe 2021: 94.445 vs 97.820). Edisi 2025 dan 2026 identik untuk 2021-2024. KEK hanya ada di edisi 2024 (2020-2023) dan 2025 (12.385); sel lain ditulis "..." / "–" di sumber. ASI eksklusif provinsi dari Satu Data NTT: 2022 78,90; 2023 66,48; 2024 72,80.
- Kategori risiko (Notebook 10): ambang de Onis et al. (2019) diterapkan pada persentase yang dipublikasikan. TTU e-PPGBM 2025 = 30,01% (4.940 dari 16.459 balita ukur), tepat di batas tinggi sehingga label sensitif terhadap perubahan kecil. SSGI 2024 semua kab/kota >=25% sehingga tidak ada kategori rendah; Malaka kosong di SSGI 2024.

## Hasil Analisis Gabungan (Notebook 05)

- `notebooks/05_analisis_gabungan_stunting.ipynb` menggabungkan stunting e-PPGBM 2025 dengan 15 faktor (kemiskinan, sanitasi, air minum, IPM, imunisasi, jaminan kesehatan, pendidikan, KB, penolong persalinan, underweight, wasting, air tak terlindung, BAB tanpa fasilitas, kematian bayi per 1.000 lahir hidup) untuk 22 kab/kota, lalu menghitung korelasi Spearman + q-value Benjamini-Hochberg, leave-one-out, kestabilan tanda 2022-2025, first-difference 2022->2025, matriks kolinearitas, dan cek silang SSGI 2021/2024. Grafik: `reports/figures/05_korelasi_stunting_2025.png`.
- Temuan utama (e-PPGBM 2025): hanya `underweight_pct` yang lolos q_BH < 0,05 (rho 0,77); `wasting_pct` (0,49) dan `ipm` (-0,49) p < 0,05 tapi q 0,11; faktor sosial-ekonomi lain lemah (|rho| < 0,4).
- Ketergantungan sumber data: dengan outcome SSGI 2021/2024, IPM (-0,69/-0,66), sanitasi (-0,61/-0,57), air minum layak (-0,65/-0,42), KB (0,60/0,50), dan kemiskinan (0,46/0,33) jauh lebih kuat; underweight tidak tersedia di SSGI. Korelasi SSGI vs e-PPGBM hanya 0,38 (2021/2022) dan 0,49 (2024).
- TTU 2025: stunting 30,01% (peringkat 3 tertinggi), underweight 27,31% (4/22), tanpa jaminan 29,05% (5/22), KB aktif 43,51% (6/22); kematian bayi 9,13 per 1.000 (peringkat 5 terendah).
- Batasan: N=22, korelasi ekologis (bukan kausal), underweight/wasting sebagian mekanis (data e-PPGBM yang sama), KB hanya sampai 2024, wasting hanya 2025, tidak ada model multivariabel.

## Analisis Utama SSGI (Notebook 06)

- `notebooks/06_analisis_utama_ssgi.ipynb` memakai stunting SSGI 2021 (N=22) dan SSGI 2024 (N=21) sebagai outcome utama, dengan faktor Susenas/BPS tahun yang sama: 8 faktor umum untuk kedua tahun + 4 faktor tambahan 2024 (imunisasi, tanpa jaminan, tanpa ijazah, underweight e-PPGBM 2024). e-PPGBM 2022/2024/2025 jadi pembanding. Grafik: `reports/figures/06_analisis_utama_ssgi.png`.
- SSGI 2021 (8 faktor, q_BH): 5 dari 8 lolos q < 0,05: IPM -0,69 (q 0,003), air minum layak -0,65 (q 0,004), sanitasi layak -0,61 (q 0,007), KB +0,60 (q 0,007, arah berlawanan dugaan), kemiskinan +0,46 (q 0,048); dokter -0,38 (q 0,10); bidan +0,05 dan kematian bayi -0,05 tidak terkait.
- SSGI 2024 (12 faktor, q_BH): 3 dari 12 lolos q < 0,05: IPM -0,66 (q 0,014), dokter -0,59 (q 0,029), sanitasi -0,57 (q 0,029); KB +0,50 (q 0,06, arah berlawanan), bidan +0,44 (p 0,044, q 0,11), air minum -0,42, imunisasi -0,36, kemiskinan +0,33, underweight e-PPGBM +0,31, tanpa ijazah +0,31, tanpa jaminan +0,06, kematian bayi -0,02.
- LOO stabil: max |delta| 0,125 (2021) dan 0,143 (2024); tanpa TTU arah tetap. First-difference SSGI 2021->2024 (N=21): tidak ada yang signifikan (KB -0,36 p 0,11; IPM -0,27 p 0,23); delta stunting rata-rata +0,39 poin, TTU +0,60, naik 11/21.
- Kolinearitas (2024): IPM vs dokter 0,76; kemiskinan vs air minum -0,75; air minum vs IPM 0,72; kemiskinan vs IPM -0,70.
- TTU: SSGI 2021 46,7% (2/22), SSGI 2024 47,3% (3/21), e-PPGBM 2025 30,01% (3/22). Faktor 2024 TTU: imunisasi 63,68 (20/21 tertinggi, terendah kedua), tanpa jaminan 32,50 (6/21), underweight e-PPGBM 28,80 (2/21), IPM 67,27 (15/21), bidan 65,30 (6/21), kematian bayi 5,00/1.000 (16/21 tertinggi = 6 terendah).

## Gizi SSGI dan HPK Provinsi (Notebook 07-08)

- `notebooks/07_ekstraksi_gizi_ssgi.ipynb` (CLI: `python src/extract_ssgi_gizi.py`) mengekstrak wasting/underweight SSGI 2021 dan 2024 per kab/kota lalu menguji same-source: dalam SSGI, underweight konsisten berkorelasi dengan stunting (2021 rho 0,53 p 0,012; 2024 rho 0,61 p 0,004), wasting tidak (2021 -0,03; 2024 0,04). Di e-PPGBM: underweight 0,79 (2024) / 0,77 (2025), wasting 0,49 (2025). Lintas sumber lebih lemah (e-PPGBM 2024 underweight vs SSGI 2024 stunting 0,31 p 0,17; SSGI 2024 underweight vs e-PPGBM 2024 stunting 0,54 p 0,012).
- TTU gizi SSGI: underweight 2021 32,4% (6/22), 2024 40,3% (5/21); wasting 2021 10,9% (10/22), 2024 16,0% (9/21).
- `notebooks/08_ekstraksi_hpk_provinsi.ipynb` (CLI: `python src/extract_hpk_provinsi.py`) mendokumentasikan bahwa K1/K4/K6, KEK, tablet Fe, ASI eksklusif, dan pernikahan dini tidak tersedia per kab/kota di NTT Dalam Angka 2023-2026 maupun Satu Data NTT (situs Dinkes/PPID NTT tidak bisa diakses; SKI 2023 hanya provinsi kecuali status gizi balita). Yang tersedia hanya level provinsi: K1/K4/K6/KEK/Fe 2021-2025 (dengan sel kosong dan revisi antar edisi) dan ASI eksklusif 2022-2024.

## Model Multivariabel Kecil (Notebook 09)

- `notebooks/09_model_multivariabel_ssgi.ipynb` menjalankan 4 model OLS 2 prediktor (HC3 robust SE, prediktor distandardisasi) pada stunting SSGI 2024 (N=21): M1 IPM + sanitasi; M2 IPM + kemiskinan; M3 sanitasi + kemiskinan; M4 IPM + dokter. Grafik: `reports/figures/09_model_multivariabel_ssgi.png`.
- Sanitasi layak satu-satunya prediktor yang konsisten negatif dan signifikan saat bersama kemiskinan: M3 beta -3,68 poin per +1 SD (p 0,025; CI -6,84 s.d. -0,53); replikasi SSGI 2021 beta -3,78 (p 0,016). Bersama IPM (M1) sanitasi -2,72 (p 0,094; 2021 -3,36 p 0,032).
- IPM negatif di semua model tetapi tidak signifikan setelah dikontrol (p 0,17-0,85); kemiskinan ~0 setelah dikontrol (p 0,88); dokter kolinear dengan IPM (VIF 3,62) dan berubah tanda di model 3 prediktor (beta +1,12 p 0,75; VIF IPM 4,13).
- Daya prediksi lemah: R2 0,21-0,30; R2_LOO 0,10 (M1), 0,04 (M3), negatif untuk M2 dan M4 (baseline RMSE 7,90). Sensitif tanpa TTS/TTU: sanitasi M3 tetap negatif (p 0,021/0,008).

## Kategori Risiko Stunting (Notebook 10)

- `notebooks/10_kategori_risiko_stunting.ipynb` mengelompokkan kabupaten/kota memakai ambang de Onis et al. (2019, WHO/UNICEF; PDF `references/de_onis_2019_prevalence_thresholds.pdf`): label WHO very low <2,5%; low 2,5-<10%; medium 10-<20%; high 20-<30%; very high >=30%, digabung menjadi rendah (<20%), sedang (20-<30%), tinggi (>=30%). Ambang 20% dan 30% sama dengan batas lama WHO sehingga pengelompokan 3 tingkat konsisten di kedua versi. Grafik: `reports/figures/10_kategori_risiko_stunting.png`; tabel: `data/processed/kategori_risiko_stunting_ntt.csv`.
- e-PPGBM 2025 (utama, 22 kab/kota): tinggi 3 (TTS 41,36; Sumba Barat Daya 38,50; TTU 30,01), sedang 5 (Belu 29,24; Malaka 25,51; Sumba Barat 23,08; Alor 22,59; Sabu Raijua 21,90), rendah 14. TTU tepat di batas 30% (4.940 dari 16.459 balita ukur), jadi label tinggi sensitif terhadap perubahan kecil.
- SSGI 2024 (21 kab/kota): tinggi 17, sedang 4 (Kota Kupang 26,9; Lembata 25,7; Nagekeo 25,0; Ngada 28,9), rendah 0 (semua >=25%). SSGI 2021 (22 kab/kota): tinggi 15, sedang 7, rendah 0. TTU tinggi/very high di kedua SSGI.
- Kategori sangat bergantung sumber: e-PPGBM 2025 vs SSGI 2024 cocok kategori 3/21 (kappa -0,01; tinggi vs tidak tinggi cocok 7/21); e-PPGBM 2024 vs SSGI 2024 cocok 1/21 (kappa -0,03); e-PPGBM 2025 vs SSGI 2021 cocok 3/22 (kappa -0,04). Jangan mencampur sumber untuk klasifikasi.
- e-PPGBM 2022-2025: kategori tinggi 0 -> 1 -> 1 -> 3; 5 kab/kota naik kategori 2024->2025 (Alor, Belu, Malaka rendah->sedang; TTS, TTU sedang->tinggi); pernah tinggi 2022-2025: Sumba Barat Daya, TTS, TTU. Lonjakan terbesar 2024->2025: TTS +17,20 poin, Belu +15,31, Malaka +10,12, Alor +9,53 (perlu verifikasi ke Dinas Kesehatan).
- Batasan: ambang WHO untuk prevalensi hasil survei; e-PPGBM berbasis posyandu sehingga klasifikasi indikatif. Deskriptif, bukan risiko individual dan bukan kausal. Malaka tidak ada di SSGI 2024.

## Heatmap Peringkat TTU (Notebook 11)

- `notebooks/11_heatmap_peringkat_ttu.ipynb` merangkum posisi TTU dalam satu gambar: heatmap 22 kab/kota x 13 outcome gizi (angka sel = peringkat, 1 = prevalensi tertinggi; warna = persentil risiko; baris TTU ditebalkan dan dikotak) dan strip peringkat risiko TTU pada 10 faktor 2024 (1 = paling berisiko; arah risiko dicantumkan di label). Grafik: `reports/figures/11_heatmap_peringkat_ttu.png`; tabel: `data/processed/peringkat_ttu_lintas_indikator.csv`.
- Stunting: TTU peringkat 2-3 di semua 6 outcome (e-PPGBM 2022-2025: 2, 2, 2, 3; SSGI 2021: 2; SSGI 2024: 3). Underweight: 2, 4, 6, 5 (4 outcome). Wasting: 13, 10, 9 (3 outcome). Rata-rata persentil risiko TTU 0,814 = peringkat 2 dari 22 (di belakang TTS 0,892; ketiga Sumba Barat Daya 0,778).
- Faktor 2024 (n=22): paling berisiko pada imunisasi dasar lengkap 2/22 (63,7%), tanpa jaminan 6/22 (32,5%), IPM 8/22 (67,3); paling tidak berisiko pada bidan 16/22, kematian bayi 16/22, tanpa ijazah 16/22. Lainnya: dokter 9/22, sanitasi layak 10/22, kemiskinan 12/22, air minum layak 14/22.
- KB tidak dimasukkan ke strip faktor karena arah korelasinya tidak konsisten (notebook 06). Peringkat relatif antar kab/kota, bukan besaran risiko atau klaim kausal; SSGI 2024 tanpa Malaka.

## Struktur Folder

```
data/
  raw/          data mentah dari sumber (jangan diedit)
  processed/    data bersih siap analisis
notebooks/      notebook Jupyter berurutan (01_, 02_, ...)
src/            fungsi/utilitas Python (extract_stunting.py, extract_factors.py, extract_factors_extra.py, extract_factors_hpk.py, extract_ssgi_gizi.py, extract_hpk_provinsi.py)
reports/
  figures/      grafik hasil
  tables/       tabel hasil
references/     PDF laporan, buku saku, literatur
```

## Cara Menjalankan

- Notebook: jalankan `notebooks/01_ekstraksi_data_stunting.ipynb`, `notebooks/02_ekstraksi_faktor_kemiskinan_sanitasi.ipynb`, `notebooks/03_ekstraksi_faktor_tambahan.ipynb`, `notebooks/04_ekstraksi_faktor_hpk.ipynb`, `notebooks/05_analisis_gabungan_stunting.ipynb`, `notebooks/06_analisis_utama_ssgi.ipynb`, `notebooks/07_ekstraksi_gizi_ssgi.ipynb`, `notebooks/08_ekstraksi_hpk_provinsi.ipynb`, `notebooks/09_model_multivariabel_ssgi.ipynb`, `notebooks/10_kategori_risiko_stunting.ipynb`, lalu `notebooks/11_heatmap_peringkat_ttu.ipynb` (Run All).
- CLI: `python src/extract_stunting.py`, `python src/extract_factors.py`, `python src/extract_factors_extra.py`, `python src/extract_factors_hpk.py`, `python src/extract_ssgi_gizi.py`, dan `python src/extract_hpk_provinsi.py` (menghasilkan ulang CSV di `data/processed/`; `extract_hpk_provinsi.py` membaca raw JSON di `data/raw/`). Notebook 05-06, 10, dan 11 tidak punya CLI; jalankan sebagai notebook.

## Environment

- Python 3.12
- Dependensi proyek (`requirements.txt`): pandas 3.0.2, numpy 2.4.2, scipy 1.18.1, matplotlib 3.11.2, pymupdf 1.28.2, jupyterlab 4.6.6, nbformat 5.11.1, nbclient 0.11.0, ipykernel 7.1.0
- Instalasi: `pip install -r requirements.txt`

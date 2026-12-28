# Di Mana Posisi TTU? — Analisis Perbandingan Stunting Balita dan Faktor Terkait di Kabupaten/Kota NTT

Proyek analisis data tentang prevalensi stunting balita di 22 kabupaten/kota Provinsi Nusa Tenggara Timur (NTT), dengan fokus pada posisi **Kabupaten Timor Tengah Utara (TTU)** dibanding daerah lain, serta faktor-faktor yang terkait.

## Pertanyaan Penelitian (draft)

1. Di mana posisi TTU dalam prevalensi stunting balita dibanding kabupaten/kota lain di NTT?
2. Kabupaten/kota mana yang termasuk kategori risiko tinggi / sedang / rendah?
3. Faktor apa saja yang berhubungan dengan prevalensi stunting antar kabupaten/kota di NTT?

## Dokumen Sumber (`references/`)

| File | Isi |
|---|---|
| `ssgi_2021_kabkota.pdf` | Buku Saku SSGI 2021 (Kemenkes). Stunting/wasting/underweight per kab/kota, termasuk NTT (hlm. 82, 117, 152). |
| `ssgi_2022_buku_saku.pdf` | Buku Saku SSGI 2022 (Kemenkes). 33 provinsi, 486 kab/kota; NTT tidak termasuk. |
| `ssgi_2024_dalam_angka.pdf` | SSGI 2024 Dalam Angka (Kemenkes). TB/U, BB/U, BB/TB per kab/kota; determinan level provinsi. |
| `ntt_dalam_angka_2023.pdf` | BPS NTT. Tabel 4.2.19: balita stunting per kab/kota 2022 (e-PPGBM); Tabel 4.3.8 sanitasi layak, 4.3.9 air minum layak, 4.6.2 kemiskinan, 4.6.5 IPM, 4.2.10 jaminan kesehatan, 4.1.19 pendidikan, 4.2.14 KB. |
| `ntt_dalam_angka_2024.pdf` | BPS NTT. Tabel 4.2.21: balita stunting per kab/kota 2023; tabel faktor yang sama (4.6.2 hlm. 388, 4.6.5 hlm. 393, 4.2.11 hlm. 310-311, 4.1.22 hlm. 283-284, 4.2.4 hlm. 299). |
| `ntt_dalam_angka_2025.pdf` | BPS NTT. Tabel 4.2.21: balita stunting per kab/kota 2024; tabel faktor yang sama (4.6.2 hlm. 394, 4.6.5 hlm. 399, 4.2.11 hlm. 306-307, 4.1.23 hlm. 279-280, 4.2.4 hlm. 295). |
| `ntt_dalam_angka_2026.pdf` | BPS NTT. Tabel 4.2.22: balita stunting per kab/kota 2025; tabel faktor yang sama (4.6.2 hlm. 420, 4.6.5 hlm. 425, 4.2.3 imunisasi hlm. 317, 4.2.12 jaminan kesehatan hlm. 332-333, 4.1.23 pendidikan hlm. 304-305, 4.2.5 KB hlm. 321, 4.3.2 sumber air minum hlm. 354-356, 4.3.4 fasilitas BAB hlm. 358). Tabel HPK: 4.2.2 penolong persalinan hlm. 316, 4.2.21 kelahiran/kematian hlm. 345-346, 4.2.23 wasting hlm. 349-350, 4.2.24 underweight hlm. 351-352; 4.2.14 ibu hamil K1/K4/KEK/Fe hanya level provinsi. |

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
- IPM: nilai 2020-2022 di edisi 2023 berbeda dari edisi 2024-2026 (rata-rata 2,2 poin, maks 3,82) — seri lama vs baru. CSV memakai 2020-2025 dari edisi 2024-2026 (saling konsisten); 2017-2019 hanya ada di edisi 2023 dan tidak dimasukkan.
- Jaminan kesehatan: blok BPJS non-PBI di edisi 2025 identik dengan nilai edisi 2024 untuk tahun sebelumnya (22/22 kab/kota untuk 2023 dan 2024) -> blok itu dibuang; 2023 diambil dari edisi 2024, 2024 dari edisi 2026. Kolom `tidak_punya_jaminan_pct` hanya tersedia 2024-2025.
- Jaminan kesehatan: jumlah semua jenis jaminan bisa >100% untuk beberapa kab/kota (mis. Sabu Raijua 2025); jangan menjumlahkan kolom jenis menjadi "punya jaminan", pakai `tidak_punya_jaminan_pct`.
- Sel `–` diperlakukan 0 dan `NA` sebagai kosong. `diploma_i_ii_pct` kosong untuk 14 kab/kota (2025). Tabel sumber air minum & fasilitas BAB hanya 2025; sel NA/kosong dihitung 0, jumlah kategori 98,3-100%.
- Pernikahan dini per kab/kota tidak tersedia di NTT Dalam Angka edisi 2023-2026 (hanya status perkawinan level provinsi, Tabel 3.1.3).
- Faktor 1.000 HPK: penolong persalinan identik antar edisi (196 sel overlap, 0 beda); `nakes_lain_pct` kosong 9 sel (Malaka & Nagekeo 2023; 7 kab/kota 2025).
- Kelahiran 2022 direvisi: edisi 2023 vs 2024 beda untuk semua 22 kab/kota pada `lahir_hidup` dan `total_kelahiran` (NTT 120.362 vs 89.564; TTU 10.404 vs 4.622) -> CSV pakai edisi terbaru (2024). Edisi 2025 tidak memuat kolom kematian ibu maternal, tetapi 2023-2024 terisi dari edisi 2024 & 2026.
- Underweight 2022 (1 desimal) - 2025; wasting hanya 2025 (edisi 2026). Persentase wasting = jumlah wasting / total balita ukur e-PPGBM (selisih maks 0,02 poin). Persentase underweight tercetak beda maks 0,12 poin dari hitungan komponen.
- Kunjungan ibu hamil K1/K4/K6, KEK, tablet Fe (Tabel 4.2.14) hanya level provinsi; ASI eksklusif tidak ada di NTT Dalam Angka.

## Hasil Analisis Gabungan (Notebook 05)

- `notebooks/05_analisis_gabungan_stunting.ipynb` menggabungkan stunting e-PPGBM 2025 dengan 15 faktor (kemiskinan, sanitasi, air minum, IPM, imunisasi, jaminan kesehatan, pendidikan, KB, penolong persalinan, underweight, wasting, air tak terlindung, BAB tanpa fasilitas, kematian bayi per 1.000 lahir hidup) untuk 22 kab/kota, lalu menghitung korelasi Spearman + q-value Benjamini-Hochberg, leave-one-out, kestabilan tanda 2022-2025, first-difference 2022->2025, matriks kolinearitas, dan cek silang SSGI 2021/2024. Grafik: `reports/figures/05_korelasi_stunting_2025.png`.
- Temuan utama (e-PPGBM 2025): hanya `underweight_pct` yang lolos q_BH < 0,05 (rho 0,77); `wasting_pct` (0,49) dan `ipm` (-0,49) p < 0,05 tapi q 0,11; faktor sosial-ekonomi lain lemah (|rho| < 0,4).
- Ketergantungan sumber data: dengan outcome SSGI 2021/2024, IPM (-0,69/-0,66), sanitasi (-0,61/-0,57), air minum layak (-0,65/-0,42), KB (0,60/0,50), dan kemiskinan (0,46/0,33) jauh lebih kuat; underweight tidak tersedia di SSGI. Korelasi SSGI vs e-PPGBM hanya 0,38 (2021/2022) dan 0,49 (2024).
- TTU 2025: stunting 30,01% (peringkat 3 tertinggi), underweight 27,31% (4/22), tanpa jaminan 29,05% (5/22), KB aktif 43,51% (6/22); kematian bayi 9,13 per 1.000 (peringkat 5 terendah).
- Batasan: N=22, korelasi ekologis (bukan kausal), underweight/wasting sebagian mekanis (data e-PPGBM yang sama), KB hanya sampai 2024, wasting hanya 2025, tidak ada model multivariabel.

## Struktur Folder

```
data/
  raw/          data mentah dari sumber (jangan diedit)
  processed/    data bersih siap analisis
notebooks/      notebook Jupyter berurutan (01_, 02_, ...)
src/            fungsi/utilitas Python (extract_stunting.py, extract_factors.py, extract_factors_extra.py, extract_factors_hpk.py)
reports/
  figures/      grafik hasil
  tables/       tabel hasil
references/     PDF laporan, buku saku, literatur
```

## Cara Menjalankan

- Notebook: jalankan `notebooks/01_ekstraksi_data_stunting.ipynb`, `notebooks/02_ekstraksi_faktor_kemiskinan_sanitasi.ipynb`, `notebooks/03_ekstraksi_faktor_tambahan.ipynb`, `notebooks/04_ekstraksi_faktor_hpk.ipynb`, lalu `notebooks/05_analisis_gabungan_stunting.ipynb` (Run All).
- CLI: `python src/extract_stunting.py`, `python src/extract_factors.py`, `python src/extract_factors_extra.py`, dan `python src/extract_factors_hpk.py` (menghasilkan ulang CSV di `data/processed/`). Notebook 05 tidak punya CLI; jalankan sebagai notebook.

## Environment

- Python 3.12 (global, `C:\Users\TIKA\AppData\Local\Programs\Python\Python312`)
- Library terpasang: pandas 3.0.2, numpy 2.4.2, scipy 1.18.1, scikit-learn 1.9.1, matplotlib 3.11.2, seaborn 0.13.2, openpyxl 3.1.5, xlsxwriter 3.2.9, pymupdf 1.28.2, nbformat, nbclient, ipykernel
- `requirements.txt` tersedia untuk reproduksi

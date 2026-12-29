# Di Mana Posisi TTU? Ringkasan Satu Halaman

**Proyek:** Analisis Perbandingan Stunting Balita dan Faktor Terkait di Kabupaten/Kota NTT
**Sumber data:** SSGI 2021 (22 kab/kota), SSGI 2024 (21 kab/kota; Malaka belum ditampilkan), e-PPGBM Dinkes NTT 2022-2025 (22 kab/kota), Susenas/BPS NTT 2021-2025, gizi SSGI, dan data HPK level provinsi.

## 1. Posisi TTU

Kabupaten Timor Tengah Utara (TTU) berada konsisten di kelompok tiga teratas prevalensi stunting NTT. Pada SSGI 2021, prevalensi stunting TTU 46,7% (peringkat 2 dari 22; NTT 37,8%), di bawah Timor Tengah Selatan (48,3%). Pada SSGI 2024, TTU 47,3% (peringkat 3 dari 21; NTT 37,0%), di bawah TTS (56,8%) dan Sumba Barat Daya (47,5%). Data e-PPGBM menunjukkan pola yang sama: 24,41% (2022), 22,61% (2023), 25,87% (2024), dan 30,01% (2025), selalu peringkat 2-3 dari 22 kab/kota.

Posisi itu tidak hanya soal stunting. Dari 13 outcome gizi yang dirangkum (stunting, underweight, wasting lintas sumber dan tahun), TTU masuk tiga besar pada 7 outcome dan lima besar pada 9 outcome; rata-rata persentil risiko 0,814, peringkat 2 dari 22 setelah TTS (0,892). Underweight TTU peringkat 2-6 dan wasting 9-13. Dengan kata lain, TTU adalah salah satu wilayah dengan beban gizi buruk tertinggi di NTT, tetapi bukan satu-satunya: TTS, Sumba Barat Daya, Rote Ndao, Malaka, dan Sabu Raijua juga tinggi.

## 2. Kategori risiko

Dengan ambang WHO/UNICEF (de Onis et al., 2019: rendah <20%, sedang 20-<30%, tinggi >=30%), e-PPGBM 2025 menempatkan 3 kabupaten/kota di kategori tinggi (TTS 41,36%; Sumba Barat Daya 38,50%; TTU 30,01%), 5 di kategori sedang (Belu, Malaka, Sumba Barat, Alor, Sabu Raijua), dan 14 di kategori rendah. TTU tepat berada di batas 30% (4.940 dari 16.459 balita ukur), sehingga label "tinggi" sensitif terhadap koreksi kecil data.

SSGI 2024 memberi gambaran lebih berat: 17 dari 21 kab/kota tinggi dan 4 sedang (Kota Kupang, Lembata, Nagekeo, Ngada), tanpa kategori rendah karena nilai terendah 25,0%. Perbedaan ini menunjukkan kategori risiko bergantung pada sumber data: e-PPGBM 2025 dan SSGI 2024 hanya cocok untuk 3 dari 21 kab/kota (kappa -0,01). Karena itu klasifikasi sebaiknya dilaporkan per sumber, tidak dicampur.

## 3. Faktor yang berhubungan

Pada e-PPGBM 2025, hanya underweight yang lolos koreksi q_BH < 0,05 (rho 0,77), dan hubungan ini sebagian mekanis karena berasal dari sumber yang sama. Dengan outcome SSGI, faktor sosial-ekonomi lebih kuat tetapi hasilnya bergantung tahun: SSGI 2021 (q < 0,05) menunjuk IPM (-0,69), air minum layak (-0,65), sanitasi layak (-0,61), KB (+0,60, berlawanan dugaan), dan kemiskinan (+0,46); SSGI 2024 menunjuk IPM (-0,66), dokter (-0,59), dan sanitasi layak (-0,57).

Setelah faktor saling dikontrol (model OLS 2 prediktor, HC3, N=21), sanitasi layak adalah satu-satunya prediktor yang konsisten: -3,68 poin stunting per +1 SD (p 0,025; CI -6,84 s.d. -0,53), dengan replikasi SSGI 2021 -3,78 (p 0,016). IPM, kemiskinan, dan dokter tidak robust setelah dikontrol, dan daya prediksi model lemah (R2_LOO 0,04-0,10 untuk M1/M3; negatif untuk M2/M4). Profil faktor TTU 2024 menonjol pada imunisasi dasar lengkap rendah (63,7%; peringkat risiko 2/22), tanpa jaminan kesehatan (32,5%; 6/22), dan IPM (67,3; 8/22); TTU relatif baik pada cakupan bidan, kematian bayi, dan penduduk tanpa ijazah (masing-masing peringkat risiko 16/22 = paling tidak berisiko).

Faktor 1.000 HPK per kab/kota (K1/K4/K6, KEK, tablet Fe, ASI eksklusif, pernikahan dini) tidak tersedia di sumber publik yang dapat diakses, sehingga tidak dapat diuji; yang tersedia hanya level provinsi.

## 4. Batasan dan tindak lanjut

Semua hasil adalah asosiasi ekologis dengan N=21-22 kab/kota, bukan klaim kausal atau risiko individual. e-PPGBM (pencatatan posyandu) tidak sebanding langsung dengan SSGI (survei): korelasi keduanya hanya 0,38 (2021/2022) dan 0,49 (2024), dan TTU 2024 tercatat 25,87% (e-PPGBM) vs 47,3% (SSGI). Ambang WHO ditujukan untuk prevalensi survei; Malaka belum ada di SSGI 2024; lonjakan e-PPGBM 2025 di TTS (+17,20 poin) dan Belu (+15,31) perlu diverifikasi ke Dinas Kesehatan.

Tindak lanjut: verifikasi data e-PPGBM 2025, pengumpulan indikator HPK per kab/kota (Profil Kesehatan NTT), dan bila memungkinkan analisis data mikro atau desain longitudinal. Untuk TTU, temuan menunjuk prioritas pada perbaikan gizi balita, cakupan imunisasi dasar lengkap, jaminan kesehatan, dan sanitasi layak.

**Rujukan:** notebook 01-11 di `notebooks/`; grafik di `reports/figures/`; tabel di `data/processed/`; ringkasan peringkat di `data/processed/peringkat_ttu_lintas_indikator.csv`.

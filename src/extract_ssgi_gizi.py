"""Ekstraksi prevalensi wasting dan underweight balita per kabupaten/kota NTT dari SSGI.

Sumber (folder references/):
- SSGI 2021 : ssgi_2021_kabkota.pdf, grafik batang hlm. 117 (wasted/BB/TB) dan 152 (underweight/BB/U);
              nilai dan label urut naik, rata-rata provinsi tercetak di ujung deret angka.
- SSGI 2024 : ssgi_2024_dalam_angka.pdf, Tabel 4.25 BB/U (PDF hal. 61) dan Tabel 4.97 BB/TB
              (PDF hal. 95); 21 kab/kota (Malaka belum ditampilkan).

Catatan: SSGI 2024 melaporkan komponen severely + moderate + normal + risiko; total = severely +
moderate. SSGI 2021 hanya melaporkan total. n sampel tiap indikator sedikit berbeda karena
pengukuran BB dan TB tidak selalu lengkap untuk anak yang sama.

Bisa dijalankan sebagai CLI: `python src/extract_ssgi_gizi.py`
"""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd
import pymupdf

from extract_stunting import KAB_ORDER, _clean_kab_2021, _float_id, _int_digits

ROOT = Path(__file__).resolve().parents[1]
REF_DIR = ROOT / "references"
OUT_DIR = ROOT / "data" / "processed"

SSGI2021_PAGES = {"total_wasting_pct": 117, "total_underweight_pct": 152}
SSGI2024_PAGES = {"bbu": 61, "bbtb": 95}
PROVINCE_LABELS = {"NTB", "NTT", "NUSA TENGGARA TIMUR"}

COLS_2021 = ["tahun", "sumber", "kabupaten_kota", "total_wasting_pct", "total_underweight_pct"]
COLS_2024 = [
    "tahun", "sumber", "kabupaten_kota",
    "severely_underweight_pct", "underweight_moderate_pct", "normal_bbu_pct", "risiko_bb_lebih_pct",
    "total_underweight_pct",
    "severely_wasting_pct", "wasting_moderate_pct", "normal_bbtb_pct", "overweight_obese_pct",
    "total_wasting_pct",
    "n_sampel_bbu", "n_sampel_bbtb",
]


def _parse_2021_chart(doc: pymupdf.Document, page_no: int) -> tuple[dict[str, float], float]:
    """Grafik batang SSGI 2021: 22 nilai urut naik + rata-rata provinsi, lalu 22 label urut sama."""
    lines = [l.strip() for l in doc[page_no - 1].get_text().split("\n") if l.strip()]
    i = 0
    while i < len(lines) and not re.fullmatch(r"[\d.,\s]+", lines[i]):
        i += 1
    if lines[i] == str(page_no):  # nomor halaman ikut terbaca sebagai baris angka
        i += 1
    nums = []
    while i < len(lines) and lines[i] != "-":
        if re.fullmatch(r"[\d.,\s]+", lines[i]):
            nums.extend(float(x.replace(",", ".")) for x in lines[i].split())
        i += 1
    assert len(nums) == 23, (page_no, len(nums))
    values, prov_avg = nums[:22], nums[22]

    labels = []
    for l in lines[i + 1:]:
        if re.fullmatch(r"[\d.,\s]+", l) or l.upper() in PROVINCE_LABELS:
            continue
        labels.append(_clean_kab_2021(l))
    assert len(labels) == 22, (page_no, len(labels))
    assert set(labels) == set(KAB_ORDER), (page_no, set(labels) ^ set(KAB_ORDER))
    return dict(zip(labels, values)), prov_avg


def extract_ssgi_2021_gizi(ref_dir: Path = REF_DIR) -> tuple[pd.DataFrame, dict[str, float]]:
    """SSGI 2021: total wasting dan total underweight per kab/kota (22 kab/kota)."""
    doc = pymupdf.open(ref_dir / "ssgi_2021_kabkota.pdf")
    parsed = {col: _parse_2021_chart(doc, page) for col, page in SSGI2021_PAGES.items()}

    df = pd.DataFrame({"kabupaten_kota": KAB_ORDER})
    for col, (values, _) in parsed.items():
        df[col] = df["kabupaten_kota"].map(values)
    assert df[COLS_2021[3:]].notna().all().all()
    df.insert(0, "sumber", "SSGI 2021")
    df.insert(0, "tahun", 2021)

    prov = {col: avg for col, (_, avg) in parsed.items()}
    for col, avg in prov.items():
        assert df[col].min() <= avg <= df[col].max(), (col, avg)
    return df[COLS_2021], prov


def _parse_ssgi2024_table(doc: pymupdf.Document, page_no: int) -> list[tuple]:
    """Tabel SSGI 2024 per kab/kota: nama lalu 4 persen (selang-seling dengan 95% CI) lalu n sampel."""
    lines = [l.strip() for l in doc[page_no - 1].get_text().split("\n") if l.strip()]
    i = lines.index("Sumba Barat")
    rows = []
    while i + 9 < len(lines) and lines[i] in KAB_ORDER:
        pcts = [_float_id(lines[i + k]) for k in (1, 3, 5, 7)]
        n = _int_digits(lines[i + 9])
        assert all(v is not None for v in pcts) and n is not None, (page_no, lines[i:i + 10])
        rows.append((lines[i], *pcts, n))
        i += 10
    return rows


def extract_ssgi_2024_gizi(ref_dir: Path = REF_DIR) -> pd.DataFrame:
    """SSGI 2024: BB/U (Tabel 4.25) dan BB/TB (Tabel 4.97) per kab/kota; 21 kab/kota tanpa Malaka."""
    doc = pymupdf.open(ref_dir / "ssgi_2024_dalam_angka.pdf")
    bbu = pd.DataFrame(
        _parse_ssgi2024_table(doc, SSGI2024_PAGES["bbu"]),
        columns=["kabupaten_kota", "severely_underweight_pct", "underweight_moderate_pct",
                 "normal_bbu_pct", "risiko_bb_lebih_pct", "n_sampel_bbu"],
    )
    bbtb = pd.DataFrame(
        _parse_ssgi2024_table(doc, SSGI2024_PAGES["bbtb"]),
        columns=["kabupaten_kota", "severely_wasting_pct", "wasting_moderate_pct",
                 "normal_bbtb_pct", "overweight_obese_pct", "n_sampel_bbtb"],
    )
    assert len(bbu) == len(bbtb) == 21, (len(bbu), len(bbtb))
    expected = set(KAB_ORDER) - {"Malaka"}
    assert set(bbu["kabupaten_kota"]) == set(bbtb["kabupaten_kota"]) == expected

    df = bbu.merge(bbtb, on="kabupaten_kota", how="inner", validate="one_to_one")
    sum_bbu = df[["severely_underweight_pct", "underweight_moderate_pct",
                  "normal_bbu_pct", "risiko_bb_lebih_pct"]].sum(axis=1)
    sum_bbtb = df[["severely_wasting_pct", "wasting_moderate_pct",
                   "normal_bbtb_pct", "overweight_obese_pct"]].sum(axis=1)
    assert (sum_bbu - 100).abs().max() <= 0.2, sum_bbu
    assert (sum_bbtb - 100).abs().max() <= 0.2, sum_bbtb

    df["total_underweight_pct"] = (df["severely_underweight_pct"] + df["underweight_moderate_pct"]).round(1)
    df["total_wasting_pct"] = (df["severely_wasting_pct"] + df["wasting_moderate_pct"]).round(1)
    df.insert(0, "sumber", "SSGI 2024")
    df.insert(0, "tahun", 2024)
    return df[COLS_2024]


def build_all(ref_dir: Path = REF_DIR, out_dir: Path = OUT_DIR) -> dict:
    g21, prov21 = extract_ssgi_2021_gizi(ref_dir)
    g24 = extract_ssgi_2024_gizi(ref_dir)

    out_dir.mkdir(parents=True, exist_ok=True)
    g21.to_csv(out_dir / "ssgi_2021_gizi_ntt_kabkota.csv", index=False)
    g24.to_csv(out_dir / "ssgi_2024_gizi_ntt_kabkota.csv", index=False)
    return {"ssgi_2021_gizi": g21, "ssgi_2024_gizi": g24, "provinsi_2021": prov21}


if __name__ == "__main__":
    data = build_all()
    for k in ["ssgi_2021_gizi", "ssgi_2024_gizi"]:
        df = data[k]
        print(f"{k}: rows={len(df)} | cols={df.shape[1]}")
    print(data["provinsi_2021"])
    print(data["ssgi_2021_gizi"].head(3).to_string(index=False))
    print(data["ssgi_2024_gizi"].head(3).to_string(index=False))

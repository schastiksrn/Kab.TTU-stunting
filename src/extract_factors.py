"""Ekstraksi faktor risiko kemiskinan, sanitasi layak, dan air minum layak per kabupaten/kota NTT.

Sumber (folder references/, BPS NTT "NTT Dalam Angka" edisi 2023-2026):
- Kemiskinan      : Tabel 4.6.2, edisi 2023 (hlm. 384), 2024 (hlm. 388), 2025 (hlm. 394), 2026 (hlm. 420)
- Sanitasi layak  : Tabel 4.3.8, edisi 2023 (hlm. 336), 2024 (hlm. 340), 2025 (hlm. 337), 2026 (hlm. 363)
- Air minum layak : Tabel 4.3.9, edisi 2023 (hlm. 337), 2024 (hlm. 341), 2025 (hlm. 338), 2026 (hlm. 364)

CLI: `python src/extract_factors.py`
"""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd
import pymupdf

from extract_stunting import KAB_ORDER, _int_digits, _table_rows

ROOT = Path(__file__).resolve().parents[1]
REF_DIR = ROOT / "references"
OUT_DIR = ROOT / "data" / "processed"

POVERTY_PAGES = [(2023, 384), (2024, 388), (2025, 394), (2026, 420)]
SANITATION_PAGES = [(2023, 336), (2024, 340), (2025, 337), (2026, 363)]
WATER_PAGES = [(2023, 337), (2024, 341), (2025, 338), (2026, 364)]


def _pct(cell: str) -> float | None:
    """Ambil angka persen pertama: 'd 37,08' -> 37.08, 'i . 70,35' -> 70.35."""
    m = re.search(r"\d+(?:[.,]\d+)?", str(cell))
    return float(m.group(0).replace(",", ".")) if m else None


def _ribu(cell: str) -> float | None:
    """Angka dengan pemisah ribuan Indonesia: '1.127,57' -> 1127.57, '36,72' -> 36.72."""
    m = re.search(r"\d[\d.,\s]*\d|\d", str(cell))
    if not m:
        return None
    s = m.group(0).replace(" ", "")
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif s.count(".") >= 1 and len(s.split(".")[-1]) == 3:
        s = s.replace(".", "")
    return float(s)


def _year_columns(rows: list[list[str]]) -> tuple[list[int | None], int]:
    """Cari baris header tahun; kembalikan (tahun per kolom, indeks baris header)."""
    for idx, r in enumerate(rows):
        years = [int(c) if re.fullmatch(r"20\d{2}", c.strip()) else None for c in r]
        if sum(y is not None for y in years) >= 3:
            return years, idx
    raise ValueError("header tahun tidak ditemukan")


def extract_wash(pages: list[tuple[int, int]], ref_dir: Path = REF_DIR) -> pd.DataFrame:
    """Tabel sanitasi layak / air minum layak: satu angka persen per kab/kota per tahun."""
    frames = []
    for edition, page_no in pages:
        doc = pymupdf.open(ref_dir / f"ntt_dalam_angka_{edition}.pdf")
        rows = _table_rows(doc, page_no)
        years, header_idx = _year_columns(rows)
        data = []
        for r in rows[header_idx + 1:]:
            if "Nusa Tenggara Timur" in r[0] or r[0].strip().startswith("(") or "Kabupaten" in r[0]:
                continue
            vals = [_pct(r[c]) if years[c] is not None and c < len(r) else None for c in range(len(years))]
            present = [v for v in vals if v is not None]
            if len(present) == sum(y is not None for y in years):
                data.append(vals)
        assert len(data) == 22, (edition, page_no, len(data))
        for kab, vals in zip(KAB_ORDER, data):
            for c, y in enumerate(years):
                if y is not None:
                    frames.append({"edisi": edition, "tahun": y, "kabupaten_kota": kab, "nilai": vals[c]})
    return pd.DataFrame(frames)


def extract_poverty(pages: list[tuple[int, int]], ref_dir: Path = REF_DIR) -> pd.DataFrame:
    """Tabel 4.6.2: garis kemiskinan, jumlah penduduk miskin (ribu), persentase per kab/kota."""
    frames = []
    for edition, page_no in pages:
        doc = pymupdf.open(ref_dir / f"ntt_dalam_angka_{edition}.pdf")
        rows = _table_rows(doc, page_no)

        block_idx = next(i for i, r in enumerate(rows) if any("Garis Kemiskinan" in c for c in r))
        years, year_idx = _year_columns(rows)

        blocks = []
        current = ""
        for c in rows[block_idx]:
            if c.strip():
                current = c.lower()
            blocks.append(current)

        cols = []
        for c, y in enumerate(years):
            if y is None or c >= len(blocks):
                continue
            if "garis kemiskinan" in blocks[c]:
                cols.append((c, y, "garis_kemiskinan_rp"))
            elif "jumlah" in blocks[c]:
                cols.append((c, y, "jumlah_penduduk_miskin_ribu"))
            elif "persentase" in blocks[c]:
                cols.append((c, y, "persentase_penduduk_miskin"))

        data = []
        for r in rows[year_idx + 1:]:
            if "Nusa Tenggara Timur" in r[0] or r[0].strip().startswith("(") or "Kabupaten" in r[0]:
                continue
            vals = {}
            ok = True
            for c, y, field in cols:
                cell = r[c] if c < len(r) else ""
                if field == "garis_kemiskinan_rp":
                    v = _int_digits(cell)
                elif field == "jumlah_penduduk_miskin_ribu":
                    v = _ribu(cell)
                else:
                    v = _pct(cell)
                if v is None:
                    ok = False
                    break
                vals[(y, field)] = v
            if ok:
                data.append(vals)
        assert len(data) == 22, (edition, page_no, len(data))
        for kab, vals in zip(KAB_ORDER, data):
            for (y, field), v in vals.items():
                frames.append({"edisi": edition, "tahun": y, "kabupaten_kota": kab, "field": field, "nilai": v})

    df = pd.DataFrame(frames)
    wide = df.pivot_table(index=["edisi", "tahun", "kabupaten_kota"], columns="field", values="nilai", aggfunc="first").reset_index()
    return wide[["edisi", "tahun", "kabupaten_kota", "garis_kemiskinan_rp", "jumlah_penduduk_miskin_ribu", "persentase_penduduk_miskin"]]


def consistency_check(df: pd.DataFrame, value_col: str) -> pd.DataFrame:
    """Bandingkan nilai tahun yang sama antar edisi; kembalikan ringkasan selisih."""
    out = []
    for (y, kab), g in df.groupby(["tahun", "kabupaten_kota"]):
        if g["edisi"].nunique() > 1:
            v = g.sort_values("edisi")[value_col]
            out.append({"tahun": y, "kabupaten_kota": kab, "max_selisih": float(v.max() - v.min())})
    return pd.DataFrame(out)


def latest_per_year(df: pd.DataFrame, value_cols: list[str]) -> pd.DataFrame:
    """Ambil nilai dari edisi terbaru untuk tiap (tahun, kabupaten_kota)."""
    idx = df.groupby(["tahun", "kabupaten_kota"])["edisi"].idxmax()
    out = df.loc[idx, ["tahun", "kabupaten_kota"] + value_cols].copy()
    return out.sort_values(["tahun", "kabupaten_kota"]).reset_index(drop=True)


def build_all(ref_dir: Path = REF_DIR, out_dir: Path = OUT_DIR) -> dict[str, pd.DataFrame]:
    san_raw = extract_wash(SANITATION_PAGES, ref_dir)
    water_raw = extract_wash(WATER_PAGES, ref_dir)
    pov_raw = extract_poverty(POVERTY_PAGES, ref_dir)

    san = latest_per_year(san_raw, ["nilai"]).rename(columns={"nilai": "sanitasi_layak_pct"})
    water = latest_per_year(water_raw, ["nilai"]).rename(columns={"nilai": "air_minum_layak_pct"})
    pov = latest_per_year(pov_raw, ["garis_kemiskinan_rp", "jumlah_penduduk_miskin_ribu", "persentase_penduduk_miskin"])

    out_dir.mkdir(parents=True, exist_ok=True)
    pov.to_csv(out_dir / "kemiskinan_ntt_kabkota_2021_2025.csv", index=False)
    san.to_csv(out_dir / "sanitasi_layak_ntt_kabkota_2018_2025.csv", index=False)
    water.to_csv(out_dir / "air_minum_layak_ntt_kabkota_2018_2025.csv", index=False)

    return {
        "kemiskinan": pov,
        "sanitasi_layak": san,
        "air_minum_layak": water,
        "raw": {"sanitasi": san_raw, "air_minum": water_raw, "kemiskinan": pov_raw},
    }


if __name__ == "__main__":
    data = build_all()
    for k in ["kemiskinan", "sanitasi_layak", "air_minum_layak"]:
        df = data[k]
        print(f"{k}: rows={len(df)} | cols={df.shape[1]} | years={sorted(df['tahun'].unique())}")
    print(data["kemiskinan"].head(3).to_string(index=False))
    print(data["sanitasi_layak"].head(3).to_string(index=False))
    print(data["air_minum_layak"].head(3).to_string(index=False))

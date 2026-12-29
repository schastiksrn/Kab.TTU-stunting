"""Ekstraksi indikator 1.000 HPK level provinsi NTT (tidak tersedia per kab/kota).

Sumber:
- NTT Dalam Angka edisi 2024 (Tabel 4.2.13, PDF hal. 313), 2025 (Tabel 4.2.13, PDF hal. 309),
  2026 (Tabel 4.2.14, PDF hal. 335): jumlah ibu hamil, K1, K4, K6, KEK, tablet Fe.
  Hanya level provinsi; edisi 2024 memuat 2020-2023, edisi 2025 memuat 2021-2024,
  edisi 2026 memuat 2021-2025. Sel "..." / "–" di sumber disimpan sebagai kosong.
- Satu Data NTT (sasando.nttprov.go.id), dataset Dinas Kesehatan Provinsi NTT
  "Cakupan Bayi yang diberi ASI Eksklusif": 2022-2024, level provinsi (raw JSON di data/raw/).

Indikator K1/K4/K6, KEK, Fe, ASI eksklusif, dan pernikahan dini tidak tersedia per kab/kota
di NTT Dalam Angka 2023-2026 maupun Satu Data NTT.

Bisa dijalankan sebagai CLI: `python src/extract_hpk_provinsi.py`
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pandas as pd
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
REF_DIR = ROOT / "references"
RAW_DIR = ROOT / "data" / "raw"
OUT_DIR = ROOT / "data" / "processed"

HPK_EDITIONS = [
    (2024, "ntt_dalam_angka_2024.pdf", 313, "Tabel 4.2.13", ["jumlah_ibu_hamil", "k1", "k4", "kek", "fe"]),
    (2025, "ntt_dalam_angka_2025.pdf", 309, "Tabel 4.2.13", ["jumlah_ibu_hamil", "k1", "k4", "kek", "fe"]),
    (2026, "ntt_dalam_angka_2026.pdf", 335, "Tabel 4.2.14", ["jumlah_ibu_hamil", "k1", "k4", "kek", "fe", "k6"]),
]
HPK_COLS = ["jumlah_ibu_hamil", "k1", "k4", "k6", "kek", "fe"]
EXPECTED_YEARS = {2024: [2020, 2021, 2022, 2023], 2025: [2021, 2022, 2023, 2024], 2026: [2021, 2022, 2023, 2024, 2025]}
ASI_RAW = "sasando_asi_eksklusif_ntt_2022_2024.json"
YEAR_RE = re.compile(r"20(?:20|21|22|23|24|25)")
MISSING_TOKENS = {"...", "…", "–", "-"}


def _num_or_none(tok: str) -> int | None:
    """'130.427' -> 130427, '...' atau '–' -> None."""
    if tok in MISSING_TOKENS:
        return None
    digits = re.sub(r"[^\d]", "", tok)
    return int(digits) if digits else None


def _parse_hpk_page(doc: pymupdf.Document, page_no: int, value_cols: list[str]) -> list[tuple]:
    """Baris tabel provinsi: tahun lalu nilai sesuai urutan kolom (sel kosong '...' / '–')."""
    lines = [l.strip() for l in doc[page_no - 1].get_text().split("\n") if l.strip()]
    rows = []
    i = 0
    while i < len(lines):
        if YEAR_RE.fullmatch(lines[i]):
            year = int(lines[i])
            vals = lines[i + 1:i + 1 + len(value_cols)]
            is_data = len(vals) == len(value_cols) and all(
                re.fullmatch(r"[\d.,]+", v) or v in MISSING_TOKENS for v in vals
            )
            if is_data:  # tahun bisa muncul lagi di judul yang terpotong baris
                rows.append((year, *[_num_or_none(v) for v in vals]))
                i += 1 + len(value_cols)
                continue
        i += 1
    return rows


def extract_hpk_edisi(ref_dir: Path = REF_DIR) -> pd.DataFrame:
    frames = []
    for edisi, fname, page_no, tabel, value_cols in HPK_EDITIONS:
        doc = pymupdf.open(ref_dir / fname)
        rows = _parse_hpk_page(doc, page_no, value_cols)
        assert [r[0] for r in rows] == EXPECTED_YEARS[edisi], (edisi, [r[0] for r in rows])
        df = pd.DataFrame(rows, columns=["tahun"] + value_cols)
        for col in HPK_COLS:
            if col not in df.columns:
                df[col] = pd.NA
        df.insert(0, "tabel", tabel)
        df.insert(0, "edisi", edisi)
        frames.append(df[["edisi", "tabel", "tahun"] + HPK_COLS])
    out = pd.concat(frames, ignore_index=True)
    for col in HPK_COLS:
        out[col] = out[col].astype("Int64")
    return out


def latest_hpk(hpk: pd.DataFrame) -> pd.DataFrame:
    """Seri 2021-2025 dari edisi terbaru yang memuat tiap tahun."""
    latest = hpk.sort_values("edisi").groupby("tahun").tail(1)
    return latest[latest["tahun"] >= 2021].sort_values("tahun").reset_index(drop=True)


def extract_asi_provinsi(raw_dir: Path = RAW_DIR) -> pd.DataFrame:
    payload = json.loads((raw_dir / ASI_RAW).read_text(encoding="utf-8"))
    rows = [
        {"tahun": int(d["tahun"]), "sumber": "Dinas Kesehatan Provinsi NTT via Satu Data NTT",
         "asi_eksklusif_pct": float(d["nilai_angka"])}
        for d in payload["data"]
    ]
    df = pd.DataFrame(rows).sort_values("tahun").reset_index(drop=True)
    assert df["tahun"].tolist() == [2022, 2023, 2024], df["tahun"].tolist()
    assert payload["metadata"]["total_records"] == 3
    return df


def build_all(ref_dir: Path = REF_DIR, raw_dir: Path = RAW_DIR, out_dir: Path = OUT_DIR) -> dict:
    hpk_all = extract_hpk_edisi(ref_dir)
    hpk_latest = latest_hpk(hpk_all)
    asi = extract_asi_provinsi(raw_dir)

    out_dir.mkdir(parents=True, exist_ok=True)
    hpk_all.to_csv(out_dir / "hpk_provinsi_ntt_semua_edisi.csv", index=False)
    hpk_latest.to_csv(out_dir / "hpk_provinsi_ntt_2021_2025.csv", index=False)
    asi.to_csv(out_dir / "asi_eksklusif_ntt_provinsi_2022_2024.csv", index=False)
    return {"hpk_semua_edisi": hpk_all, "hpk_2021_2025": hpk_latest, "asi_eksklusif": asi}


if __name__ == "__main__":
    data = build_all()
    for k, df in data.items():
        print(f"{k}: rows={len(df)} | cols={df.shape[1]}")
    print(data["hpk_2021_2025"].to_string(index=False))
    print(data["asi_eksklusif"].to_string(index=False))

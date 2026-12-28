"""Ekstraksi faktor 1.000 Hari Pertama Kehidupan (HPK) per kabupaten/kota NTT.

Sumber (folder references/, BPS NTT "NTT Dalam Angka" edisi 2023-2026):
- Penolong persalinan ALH terakhir (dokter, bidan, tenaga kesehatan lain):
    Tabel 4.2.2, edisi 2023 (hlm. 292), 2024 (295), 2025 (291), 2026 (316) -> 2021-2025
- Kelahiran dan kematian bayi/balita (hitungan Dinas Kesehatan):
    Tabel 4.2.18/4.2.20/4.2.21, edisi 2023 (318-319), 2024 (322-323), 2025 (319-320), 2026 (345-346)
- Balita underweight (2022-2025) dan wasting (2025):
    Tabel 4.2.21/4.2.23/4.2.24, edisi 2023 (324-325), 2024 (328-329), 2025 (325-326), 2026 (351-352);
    wasting: edisi 2026 (349-350)

Catatan: kunjungan ibu hamil K1/K4/K6, KEK, dan tablet Fe (Tabel 4.2.14) hanya tersedia level provinsi.

CLI: `python src/extract_factors_hpk.py`
"""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd
import pymupdf

from extract_factors_extra import _cell_value, _data_rows
from extract_stunting import KAB_ORDER, _int_digits, _table_rows

ROOT = Path(__file__).resolve().parents[1]
REF_DIR = ROOT / "references"
OUT_DIR = ROOT / "data" / "processed"

PENOLONG_PAGES = [(2023, 292), (2024, 295), (2025, 291), (2026, 316)]
PENOLONG_COLS = {"dokter": "dokter_pct", "bidan": "bidan_pct", "tenaga kesehatan lain": "nakes_lain_pct"}

KELAHIRAN_PAGES = [(2023, 318, 319), (2024, 322, 323), (2025, 319, 320), (2026, 345, 346)]
KELAHIRAN_COLS = [
    "lahir_hidup", "lahir_mati", "total_kelahiran",
    "kematian_bayi", "kematian_anak_balita", "kematian_balita", "kematian_ibu_maternal",
]

UNDERWEIGHT_PAGES = [(2023, 324, 325), (2024, 328, 329), (2025, 325, 326), (2026, 351, 352)]
WASTING_PAGES = [(2026, 349, 350)]
GIZI_COLS = ["underweight_jumlah", "underweight_pct", "wasting_jumlah", "wasting_pct"]


def _count(cell: str) -> int | None:
    """Hitungan bulat: '2 318' -> 2318, '3.737' -> 3737, '–' -> 0, 'NA'/kosong -> None."""
    v = _int_digits(cell)
    if v is not None:
        return v
    return 0 if "–" in str(cell) else None


def _latest_wide(raw: pd.DataFrame, value_cols: list[str], value_name: str) -> pd.DataFrame:
    idx = raw.groupby(["tahun", "kabupaten_kota", "jenis"])["edisi"].idxmax()
    latest = raw.loc[idx]
    return latest.pivot(index=["tahun", "kabupaten_kota"], columns="jenis", values=value_name).reset_index()


def _year_from_header(cell: str) -> int | None:
    return int(cell) if re.fullmatch(r"20\d{2}", cell.strip()) else None


def extract_penolong_persalinan_raw(ref_dir: Path = REF_DIR) -> pd.DataFrame:
    frames = []
    for edition, page_no in PENOLONG_PAGES:
        doc = pymupdf.open(ref_dir / f"ntt_dalam_angka_{edition}.pdf")
        rows = _table_rows(doc, page_no)
        blocks, current = [], ""
        for c in rows[0]:
            if c.strip() and not c.lower().startswith("kabupaten"):
                current = c
            blocks.append(current)
        cols = []
        for i, (b, y) in enumerate(zip(blocks, rows[1])):
            year = _year_from_header(y)
            if i == 0 or year is None:
                continue
            jenis = next((k for k in PENOLONG_COLS if k in b.lower()), None)
            assert jenis is not None, (edition, page_no, b)
            cols.append((i, jenis, year))
        assert len(cols) == 6, (edition, page_no, cols)
        for kab, r in zip(KAB_ORDER, _data_rows(rows)):
            for i, jenis, year in cols:
                frames.append({
                    "edisi": edition, "tahun": year, "kabupaten_kota": kab,
                    "jenis": jenis, "nilai": _cell_value(r[i]) if i < len(r) else None,
                })
    return pd.DataFrame(frames)


def build_penolong_persalinan(raw: pd.DataFrame) -> pd.DataFrame:
    wide = _latest_wide(raw, list(PENOLONG_COLS.values()), "nilai").rename(columns=PENOLONG_COLS)
    cols = ["tahun", "kabupaten_kota"] + list(PENOLONG_COLS.values())
    assert len(wide) == 22 * 5, wide.shape
    vals = wide[list(PENOLONG_COLS.values())]
    total = vals.sum(axis=1)
    complete = vals.notna().all(axis=1)
    # 7 kab/kota 2025: nakes_lain_pct 'NA' -> tidak diisi; baris lengkap harus berjumlah 100
    assert (total - 100).abs().le(0.05)[complete].all(), wide[complete & ((total - 100).abs() > 0.05)]
    assert total.le(100.05).all(), wide[total > 100.05]
    return wide[cols].sort_values(["tahun", "kabupaten_kota"]).reset_index(drop=True)


def _labelled_year_cols(rows: list[list[str]], key_fn) -> list[tuple[int, str, int]]:
    """rows[1] = label sub-blok (forward-fill), rows[2] = tahun."""
    labels, current = [], ""
    for c in rows[1]:
        if c.strip():
            current = c
        labels.append(current)
    cols = []
    for i, (lab, y) in enumerate(zip(labels, rows[2])):
        year = _year_from_header(y)
        if i > 0 and year is not None:
            cols.append((i, key_fn(lab.lower()), year))
    return cols


def _births_key(label: str) -> str:
    if "lahir hidup" in label:
        return "lahir_hidup"
    if "lahir mati" in label:
        return "lahir_mati"
    if "jumlah" in label:
        return "total_kelahiran"
    raise ValueError(label)


def _deaths_key(label: str) -> str:
    if "anak balita" in label:
        return "kematian_anak_balita"
    if "bayi" in label:
        return "kematian_bayi"
    if "balita" in label:
        return "kematian_balita"
    if "ibu" in label:
        return "kematian_ibu_maternal"
    raise ValueError(label)


def extract_kelahiran_kematian_raw(ref_dir: Path = REF_DIR) -> pd.DataFrame:
    frames = []
    for edition, p_birth, p_death in KELAHIRAN_PAGES:
        doc = pymupdf.open(ref_dir / f"ntt_dalam_angka_{edition}.pdf")
        # edisi 2025 hanya memuat 3 blok kematian (tanpa Ibu Maternal); tahun yang sama diambil dari edisi lain
        for page_no, key_fn in ((p_birth, _births_key), (p_death, _deaths_key)):
            rows = _table_rows(doc, page_no)
            cols = _labelled_year_cols(rows, key_fn)
            assert len(cols) in (6, 8), (edition, page_no, cols)
            for kab, r in zip(KAB_ORDER, _data_rows(rows)):
                for i, jenis, year in cols:
                    frames.append({
                        "edisi": edition, "tahun": year, "kabupaten_kota": kab,
                        "jenis": jenis, "jumlah": _count(r[i]) if i < len(r) else None,
                    })
    return pd.DataFrame(frames)


def build_kelahiran_kematian(raw: pd.DataFrame) -> pd.DataFrame:
    wide = _latest_wide(raw, KELAHIRAN_COLS, "jumlah")
    cols = ["tahun", "kabupaten_kota"] + KELAHIRAN_COLS
    assert len(wide) == 22 * 5, wide.shape
    diff = (wide["total_kelahiran"] - wide["lahir_hidup"] - wide["lahir_mati"]).abs()
    assert diff.le(1).all(), wide[diff > 1]
    return wide[cols].sort_values(["tahun", "kabupaten_kota"]).reset_index(drop=True)


def _gizi_key(label: str) -> str:
    l = label.lower()
    if "persentase" in l and "wasting" in l:
        return "wasting_pct_tercetak"
    if "persentase" in l:
        return "underweight_pct_tercetak"
    if l.startswith("wasting"):
        return "wasting_jumlah_tercetak"
    if l == "underweight":
        return "underweight_jumlah_tercetak"
    if "gizi buruk" in l:
        return "gizi_buruk"
    if "gizi kurang" in l:
        return "gizi_kurang"
    if "sangat kurang" in l:
        return "sangat_kurang"
    if "kurang" in l:
        return "kurang"
    if "normal" in l:
        return "normal"
    if "resiko gizi lebih" in l:
        return "resiko_gizi_lebih"
    if "gizi lebih" in l:
        return "gizi_lebih"
    if "obesitas" in l:
        return "obesitas"
    if "resiko lebih" in l:
        return "resiko_lebih"
    raise ValueError(label)


def _gizi_labels(rows: list[list[str]]) -> list[str]:
    """Label kolom nilai: sub-label rows[1] bila ada, selain itu label rows[0]."""
    labels = []
    for i in range(1, len(rows[0])):
        top = rows[0][i].strip() if i < len(rows[0]) else ""
        sub = rows[1][i].strip() if len(rows) > 1 and i < len(rows[1]) else ""
        if re.fullmatch(r"\(\d+\)", sub):
            sub = ""
        labels.append(sub or top)
    return labels


def extract_gizi_raw(ref_dir: Path = REF_DIR) -> pd.DataFrame:
    """Underweight (2 halaman/edisi, 2022-2025) dan wasting (2025, edisi 2026)."""
    frames = []
    for group, editions in (("underweight", UNDERWEIGHT_PAGES), ("wasting", WASTING_PAGES)):
        for edition, p_counts, p_pct in editions:
            doc = pymupdf.open(ref_dir / f"ntt_dalam_angka_{edition}.pdf")
            for page_no in (p_counts, p_pct):
                rows = _table_rows(doc, page_no)
                labels = [_gizi_key(l) for l in _gizi_labels(rows)]
                for kab, r in zip(KAB_ORDER, _data_rows(rows)):
                    for i, jenis in enumerate(labels, start=1):
                        cell = r[i] if i < len(r) else ""
                        if jenis.endswith("_pct_tercetak"):
                            val = _cell_value(cell)
                        else:
                            val = _count(cell)
                        frames.append({
                            "edisi": edition, "tahun": edition - 1, "kabupaten_kota": kab,
                            "kelompok": group, "jenis": jenis, "nilai": val,
                        })
    return pd.DataFrame(frames)


def build_gizi(raw: pd.DataFrame) -> pd.DataFrame:
    """Hitungan dan persentase tercetak (underweight 2022-2025, wasting 2025)."""
    idx = raw.groupby(["tahun", "kabupaten_kota", "jenis"])["edisi"].idxmax()
    latest = raw.loc[idx]
    wide = latest.pivot(index=["tahun", "kabupaten_kota"], columns="jenis", values="nilai").reset_index()
    assert len(wide) == 22 * 4, wide.shape

    # underweight: jumlah komponen = sangat kurang + kurang; pct tercetak beda <= 0.12 dari hitungan komponen
    uw_sum = wide["sangat_kurang"] + wide["kurang"]
    uw_total = uw_sum + wide["normal"] + wide["resiko_lebih"]
    uw_pct = (uw_sum / uw_total * 100).round(2)
    assert (wide["underweight_jumlah_tercetak"] - uw_sum).abs().le(1).all()
    assert (wide["underweight_pct_tercetak"] - uw_pct).abs().le(0.15).all()

    # wasting (2025): pct tercetak memakai total balita ukur e-PPGBM, bukan jumlah 6 kategori
    w = wide.dropna(subset=["wasting_jumlah_tercetak"])
    w_sum = w["gizi_buruk"] + w["gizi_kurang"]
    assert len(w) == 22 and (w["wasting_jumlah_tercetak"] - w_sum).abs().le(1).all()

    wide["underweight_jumlah"] = wide["underweight_jumlah_tercetak"].astype("Int64")
    wide["underweight_pct"] = wide["underweight_pct_tercetak"]
    wide["wasting_jumlah"] = wide["wasting_jumlah_tercetak"].astype("Int64")
    wide["wasting_pct"] = wide["wasting_pct_tercetak"]
    cols = ["tahun", "kabupaten_kota"] + GIZI_COLS
    return wide[cols].sort_values(["tahun", "kabupaten_kota"]).reset_index(drop=True)


def build_all(ref_dir: Path = REF_DIR, out_dir: Path = OUT_DIR) -> dict[str, pd.DataFrame]:
    penolong_raw = extract_penolong_persalinan_raw(ref_dir)
    kelahiran_raw = extract_kelahiran_kematian_raw(ref_dir)
    gizi_raw = extract_gizi_raw(ref_dir)

    out = {
        "penolong_persalinan": build_penolong_persalinan(penolong_raw),
        "kelahiran_kematian": build_kelahiran_kematian(kelahiran_raw),
        "gizi_balita": build_gizi(gizi_raw),
    }
    files = {
        "penolong_persalinan": "penolong_persalinan_ntt_kabkota_2021_2025.csv",
        "kelahiran_kematian": "kelahiran_kematian_ntt_kabkota_2021_2025.csv",
        "gizi_balita": "gizi_balita_ntt_kabkota_2022_2025.csv",
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    for k, fname in files.items():
        out[k].to_csv(out_dir / fname, index=False)

    out["raw"] = {"penolong": penolong_raw, "kelahiran": kelahiran_raw, "gizi": gizi_raw}
    return out


if __name__ == "__main__":
    data = build_all()
    for k in ["penolong_persalinan", "kelahiran_kematian", "gizi_balita"]:
        df = data[k]
        print(f"{k}: rows={len(df)} | cols={df.shape[1]} | years={sorted(df['tahun'].unique())}")
    print(data["penolong_persalinan"].tail(3).to_string(index=False))
    print(data["kelahiran_kematian"].tail(3).to_string(index=False))
    print(data["gizi_balita"].tail(3).to_string(index=False))

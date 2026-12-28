"""Ekstraksi faktor risiko tambahan per kabupaten/kota NTT: IPM, imunisasi, jaminan kesehatan,
pendidikan tertinggi, KB aktif, serta rincian sumber air minum dan fasilitas BAB.

Sumber (folder references/, BPS NTT "NTT Dalam Angka" edisi 2023-2026):
- IPM                     : Tabel 4.6.5, edisi 2023 (hlm. 389), 2024 (393), 2025 (399), 2026 (425)
- Imunisasi dasar lengkap : Tabel 4.2.3, edisi 2026 (hlm. 317)
- Jaminan kesehatan       : Tabel 4.2.10/4.2.11/4.2.12, edisi 2023 (307-308), 2024 (310-311),
                            2025 (306-307), 2026 (332-333)
- Pendidikan tertinggi    : Tabel 4.1.19/4.1.22/4.1.23, edisi 2023 (280-281), 2024 (283-284),
                            2025 (279-280), 2026 (304-305)
- Peserta KB aktif (%)    : Tabel 4.2.4/4.2.5, edisi 2024 (299), 2025 (295), 2026 (321)
- Sumber air minum & BAB  : Tabel 4.3.2 (354-356) dan 4.3.4 (358), edisi 2026

CLI: `python src/extract_factors_extra.py`
"""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd
import pymupdf

from extract_factors import _pct
from extract_stunting import KAB_ORDER, _table_rows

ROOT = Path(__file__).resolve().parents[1]
REF_DIR = ROOT / "references"
OUT_DIR = ROOT / "data" / "processed"

IPM_PAGES = [(2023, 389), (2024, 393), (2025, 399), (2026, 425)]
IMUNISASI_PAGES = [(2026, 317)]
KB_PAGES = [(2024, 299), (2025, 295), (2026, 321)]
PENDIDIKAN_PAGES = [(2023, 280, 281), (2024, 283, 284), (2025, 279, 280), (2026, 304, 305)]
JAMINAN_PAGES = [(2023, 307, 308), (2024, 310, 311), (2025, 306, 307), (2026, 332, 333)]
AIR_PAGES = [354, 355, 356]
BAB_PAGES = [358]

JAMINAN_COLS = {
    "bpjs_pbi": "bpjs_pbi_pct",
    "bpjs_non_pbi": "bpjs_non_pbi_pct",
    "jamkesda": "jamkesda_pct",
    "asuransi_swasta": "asuransi_swasta_pct",
    "perusahaan_kantor": "perusahaan_kantor_pct",
    "tidak_punya": "tidak_punya_jaminan_pct",
}

PENDIDIKAN_COLS = {
    "tidak punya": "tidak_punya_ijazah_pct",
    "tamat sekolah dasar": "tamat_sd_pct",
    "tamat sltp": "tamat_sltp_pct",
    "tamat smu general": "tamat_smu_pct",
    "tamat smu kejuruan": "tamat_smk_pct",
    "tamat diploma iv": "diploma_iv_s1_pct",
    "tamat diploma i": "diploma_i_ii_pct",
    "tamat akademi": "diploma_iii_pct",
    "jumlah": "total_pct",
}
PENDIDIKAN_ORDER = [
    "tidak_punya_ijazah_pct", "tamat_sd_pct", "tamat_sltp_pct", "tamat_smu_pct", "tamat_smk_pct",
    "diploma_i_ii_pct", "diploma_iii_pct", "diploma_iv_s1_pct", "total_pct",
]


def _cell_value(cell: str) -> float | None:
    """'d 37,08' -> 37.08, '–' -> 0.0 (nol), 'NA'/kosong -> None."""
    s = str(cell).strip()
    if not s:
        return None
    v = _pct(s)
    if v is not None:
        return v
    return None if "NA" in s.upper() else 0.0


def _data_rows(rows: list[list[str]]) -> list[list[str]]:
    """Baris data 22 kab/kota (label berawalan nomor, termasuk 'Kota / Municipality 1. Kota Kupang')."""
    data = [r for r in rows if re.match(r"^\D*\d+\.", r[0])]
    assert len(data) == 22, len(data)
    return data


def _year_grid(doc: pymupdf.Document, page_no: int) -> tuple[list[int | None], list[list[str]]]:
    """Tabel dengan baris header berisi tahun; kembalikan (tahun per kolom, baris data)."""
    rows = _table_rows(doc, page_no)
    years = [int(c) if re.fullmatch(r"20\d{2}", c.strip()) else None for c in rows[0]]
    assert sum(y is not None for y in years) >= 3, (page_no, rows[0])
    return years, _data_rows(rows)


def _extract_year_series(edition_pages: list[tuple[int, int]], ref_dir: Path) -> pd.DataFrame:
    """Tabel 'satu angka per kab/kota per tahun' -> long df (edisi, tahun, kabupaten_kota, nilai)."""
    frames = []
    for edition, page_no in edition_pages:
        doc = pymupdf.open(ref_dir / f"ntt_dalam_angka_{edition}.pdf")
        years, data = _year_grid(doc, page_no)
        for kab, r in zip(KAB_ORDER, data):
            for c, y in enumerate(years):
                if y is not None and c < len(r):
                    frames.append({"edisi": edition, "tahun": y, "kabupaten_kota": kab, "nilai": _cell_value(r[c])})
    return pd.DataFrame(frames)


def _latest_per_year(df: pd.DataFrame, value_cols: list[str]) -> pd.DataFrame:
    """Ambil nilai dari edisi terbaru untuk tiap (tahun, kabupaten_kota)."""
    idx = df.groupby(["tahun", "kabupaten_kota"])["edisi"].idxmax()
    out = df.loc[idx, ["tahun", "kabupaten_kota"] + value_cols].copy()
    return out.sort_values(["tahun", "kabupaten_kota"]).reset_index(drop=True)


def extract_ipm(ref_dir: Path = REF_DIR) -> pd.DataFrame:
    """IPM 2020-2025. Edisi 2023 memakai seri lama (berbeda s.d. 3,82 poin untuk 2020-2022)."""
    raw = _extract_year_series(IPM_PAGES, ref_dir)
    latest = _latest_per_year(raw, ["nilai"])
    ipm = latest[latest["tahun"] >= 2020].rename(columns={"nilai": "ipm"}).reset_index(drop=True)
    assert len(ipm) == 22 * 6, len(ipm)
    return ipm


def extract_imunisasi(ref_dir: Path = REF_DIR) -> pd.DataFrame:
    """Persentase anak umur 12-23 bulan dengan imunisasi dasar lengkap, 2023-2025 (edisi 2026)."""
    raw = _extract_year_series(IMUNISASI_PAGES, ref_dir)
    df = raw.rename(columns={"nilai": "imunisasi_dasar_lengkap_pct"})[["tahun", "kabupaten_kota", "imunisasi_dasar_lengkap_pct"]]
    assert len(df) == 22 * 3 and df["imunisasi_dasar_lengkap_pct"].notna().all(), df.shape
    return df.sort_values(["tahun", "kabupaten_kota"]).reset_index(drop=True)


def extract_kb(ref_dir: Path = REF_DIR) -> pd.DataFrame:
    """Persentase PUS yang sedang memakai alat KB/cara tradisional, 2019-2024."""
    raw = _extract_year_series(KB_PAGES, ref_dir)
    df = _latest_per_year(raw, ["nilai"]).rename(columns={"nilai": "pus_pakai_kb_pct"})
    assert len(df) == 22 * 6, len(df)
    return df


def _key_of_jaminan(block: str) -> str:
    b = block.lower()
    if "tidak punya" in b:
        return "tidak_punya"
    if "penerima bantuan" in b and "non" not in b:
        return "bpjs_pbi"
    if "non" in b and "penerima" in b:
        return "bpjs_non_pbi"
    if "jamkesda" in b:
        return "jamkesda"
    if "asuransi" in b:
        return "asuransi_swasta"
    if "perusahaan" in b:
        return "perusahaan_kantor"
    raise ValueError(block)


def extract_jaminan_kesehatan_raw(ref_dir: Path = REF_DIR) -> pd.DataFrame:
    """Tabel jaminan kesehatan (2 halaman per edisi): long df edisi, tahun, kabupaten_kota, jenis, nilai."""
    frames = []
    for edition, p_left, p_right in JAMINAN_PAGES:
        doc = pymupdf.open(ref_dir / f"ntt_dalam_angka_{edition}.pdf")
        for page_no in (p_left, p_right):
            rows = _table_rows(doc, page_no)
            blocks, current = [], ""
            for c in rows[0]:
                if any(k in c.lower() for k in ["bpjs", "jamkesda", "asuransi", "perusahaan", "tidak punya"]):
                    current = c
                blocks.append(current)
            cols = []
            for i, (b, y) in enumerate(zip(blocks, rows[1])):
                if i > 0 and re.fullmatch(r"20\d{2}", y.strip()):
                    cols.append((i, _key_of_jaminan(b), int(y)))
            assert cols, (edition, page_no)
            for kab, r in zip(KAB_ORDER, _data_rows(rows)):
                for i, jenis, y in cols:
                    frames.append({
                        "edisi": edition, "tahun": y, "kabupaten_kota": kab,
                        "jenis": jenis, "nilai": _cell_value(r[i]) if i < len(r) else None,
                    })
    return pd.DataFrame(frames)


def build_jaminan_kesehatan(raw: pd.DataFrame) -> pd.DataFrame:
    """Buang blok non-PBI edisi 2025 (salinan nilai edisi 2024), lalu ambil edisi terbaru per tahun."""
    non_pbi = raw[raw["jenis"] == "bpjs_non_pbi"]
    ed25 = non_pbi[non_pbi["edisi"] == 2025].set_index(["tahun", "kabupaten_kota"])["nilai"]
    ed24 = non_pbi[non_pbi["edisi"] == 2024].set_index(["tahun", "kabupaten_kota"])["nilai"]
    for y in (2023, 2024):
        a = ed25.loc[y].reindex(KAB_ORDER)
        b = ed24.loc[y - 1].reindex(KAB_ORDER)
        same = ((a == b) | (a.isna() & b.isna())).all()
        assert same, f"blok non-PBI edisi 2025 tahun {y} bukan salinan tahun {y - 1} edisi 2024"

    clean = raw[~((raw["edisi"] == 2025) & (raw["jenis"] == "bpjs_non_pbi"))]
    idx = clean.groupby(["tahun", "kabupaten_kota", "jenis"])["edisi"].idxmax()
    latest = clean.loc[idx]
    wide = latest.pivot_table(index=["tahun", "kabupaten_kota"], columns="jenis", values="nilai", aggfunc="first").reset_index()
    wide = wide.rename(columns=JAMINAN_COLS)
    cols = ["tahun", "kabupaten_kota"] + list(JAMINAN_COLS.values())
    assert len(wide) == 22 * 5, wide.shape
    return wide[cols].sort_values(["tahun", "kabupaten_kota"]).reset_index(drop=True)


def extract_pendidikan(ref_dir: Path = REF_DIR) -> pd.DataFrame:
    """Pendidikan tertinggi ditamatkan penduduk 10+ per kab/kota, 2022-2025 (2 halaman per edisi)."""
    frames = []
    for edition, p_left, p_right in PENDIDIKAN_PAGES:
        doc = pymupdf.open(ref_dir / f"ntt_dalam_angka_{edition}.pdf")
        year = edition - 1
        title = " ".join(doc[p_left - 1].get_text().split())
        assert f"Timur, {year}" in title, (edition, title[:200])
        rec = {}
        for page_no in (p_left, p_right):
            rows = _table_rows(doc, page_no)
            headers = [c.lower() for c in rows[0][1:]]
            data = _data_rows(rows)
            for kab, r in zip(KAB_ORDER, data):
                for h, cell in zip(headers, r[1:]):
                    field = next(v for k, v in PENDIDIKAN_COLS.items() if k in h)
                    rec.setdefault(kab, {})[field] = _cell_value(cell)
        for kab in KAB_ORDER:
            frames.append({"tahun": year, "kabupaten_kota": kab, **rec[kab]})
    df = pd.DataFrame(frames)
    cols = ["tahun", "kabupaten_kota"] + PENDIDIKAN_ORDER
    assert len(df) == 22 * 4 and df["total_pct"].eq(100).all(), (df.shape, df["total_pct"].unique())
    return df[cols].sort_values(["tahun", "kabupaten_kota"]).reset_index(drop=True)


def _page_value_rows(doc: pymupdf.Document, page_no: int) -> list[list[float | None]]:
    """Nilai semua kolom (selain label) untuk 22 kab/kota pada satu halaman."""
    rows = _table_rows(doc, page_no)
    return [[_cell_value(c) for c in r[1:]] for r in _data_rows(rows)]


def extract_wash_detail(ref_dir: Path = REF_DIR) -> pd.DataFrame:
    """Rincian sumber air minum utama (Tabel 4.3.2) dan fasilitas BAB (Tabel 4.3.4), 2025."""
    doc = pymupdf.open(ref_dir / "ntt_dalam_angka_2026.pdf")
    air_cols = [
        "sumber_air_leding_pct", "sumber_air_pompa_pct", "sumber_air_kemasan_pct",
        "sumber_air_sumur_terlindung_pct", "sumber_air_sumur_tak_terlindung_pct",
        "sumber_air_mata_air_terlindung_pct", "sumber_air_mata_air_tak_terlindung_pct",
        "sumber_air_lainnya_pct",
    ]
    bab_cols = [
        "bab_sendiri_pct", "bab_bersama_komunal_pct", "bab_mck_umum_pct",
        "bab_tidak_digunakan_pct", "bab_tidak_ada_fasilitas_pct",
    ]
    air = {kab: [] for kab in KAB_ORDER}
    for page_no in AIR_PAGES:
        for kab, vals in zip(KAB_ORDER, _page_value_rows(doc, page_no)):
            air[kab].extend(vals)
    bab = {kab: vals for kab, vals in zip(KAB_ORDER, _page_value_rows(doc, BAB_PAGES[0]))}

    frames = []
    for kab in KAB_ORDER:
        # sel NA/kosong pada tabel ini dihitung 0; selisih jumlah kategori vs 100 dibatasi 2 poin
        a = [0.0 if v is None else v for v in air[kab]]
        b = [0.0 if v is None else v for v in bab[kab]]
        assert len(a) == len(air_cols) + 1 and len(b) == len(bab_cols) + 1, (kab, len(a), len(b))
        assert abs(a[-1] - 100) < 0.01 and abs(b[-1] - 100) < 0.01, (kab, a[-1], b[-1])
        assert abs(sum(a[:-1]) - 100) <= 2 and abs(sum(b[:-1]) - 100) <= 2, (kab, sum(a[:-1]), sum(b[:-1]))
        frames.append({"tahun": 2025, "kabupaten_kota": kab, **dict(zip(air_cols, a[:-1])), **dict(zip(bab_cols, b[:-1]))})
    return pd.DataFrame(frames)


def build_all(ref_dir: Path = REF_DIR, out_dir: Path = OUT_DIR) -> dict[str, pd.DataFrame]:
    ipm_raw = _extract_year_series(IPM_PAGES, ref_dir)
    jaminan_raw = extract_jaminan_kesehatan_raw(ref_dir)
    kb_raw = _extract_year_series(KB_PAGES, ref_dir)

    out = {
        "ipm": extract_ipm(ref_dir),
        "imunisasi": extract_imunisasi(ref_dir),
        "jaminan_kesehatan": build_jaminan_kesehatan(jaminan_raw),
        "pendidikan": extract_pendidikan(ref_dir),
        "kb": extract_kb(ref_dir),
        "air_bersih_bab": extract_wash_detail(ref_dir),
    }
    files = {
        "ipm": "ipm_ntt_kabkota_2020_2025.csv",
        "imunisasi": "imunisasi_dasar_lengkap_ntt_kabkota_2023_2025.csv",
        "jaminan_kesehatan": "jaminan_kesehatan_ntt_kabkota_2021_2025.csv",
        "pendidikan": "pendidikan_tertinggi_ntt_kabkota_2022_2025.csv",
        "kb": "kb_peserta_aktif_ntt_kabkota_2019_2024.csv",
        "air_bersih_bab": "air_bersih_bab_ntt_kabkota_2025.csv",
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    for k, fname in files.items():
        out[k].to_csv(out_dir / fname, index=False)

    out["raw"] = {"ipm": ipm_raw, "jaminan_kesehatan": jaminan_raw, "kb": kb_raw}
    return out


if __name__ == "__main__":
    data = build_all()
    for k in ["ipm", "imunisasi", "jaminan_kesehatan", "pendidikan", "kb", "air_bersih_bab"]:
        df = data[k]
        print(f"{k}: rows={len(df)} | cols={df.shape[1]} | years={sorted(df['tahun'].unique())}")
    print(data["ipm"].tail(3).to_string(index=False))
    print(data["imunisasi"].head(3).to_string(index=False))
    print(data["jaminan_kesehatan"].tail(3).to_string(index=False))
    print(data["pendidikan"].head(3).to_string(index=False))
    print(data["kb"].head(3).to_string(index=False))
    print(data["air_bersih_bab"].head(3).to_string(index=False))

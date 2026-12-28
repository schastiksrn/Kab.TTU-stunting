"""Ekstraksi data prevalensi stunting balita per kabupaten/kota NTT dari PDF resmi.

Sumber (folder references/):
- SSGI 2021 : ssgi_2021_kabkota.pdf, hlm. 82 (grafik batang; nilai & label berupa teks)
- SSGI 2024 : ssgi_2024_dalam_angka.pdf, Tabel 4.61 (hlm. 55 / PDF hal. 79) dan Tabel 4.3 (hlm. 23 / PDF hal. 47)
- e-PPGBM (Dinas Kesehatan NTT, dipublikasikan BPS NTT "NTT Dalam Angka"):
    2022 : ntt_dalam_angka_2023.pdf, Tabel 4.2.19 (hlm. 251-252 / PDF hal. 320-321)
    2023 : ntt_dalam_angka_2024.pdf, Tabel 4.2.21 (hlm. 264-265 / PDF hal. 324-325)
    2024 : ntt_dalam_angka_2025.pdf, Tabel 4.2.21 (hlm. 263-264 / PDF hal. 321-322)
    2025 : ntt_dalam_angka_2026.pdf, Tabel 4.2.22 (hlm. 279-280 / PDF hal. 347-348)

Bisa dijalankan sebagai CLI: `python src/extract_stunting.py`
"""

from __future__ import annotations

import contextlib
import io
import re
from pathlib import Path

import pandas as pd
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
REF_DIR = ROOT / "references"
OUT_DIR = ROOT / "data" / "processed"

# Urutan baku 22 kabupaten/kota NTT (sesuai urutan tabel BPS)
KAB_ORDER = [
    "Sumba Barat", "Sumba Timur", "Kupang", "Timor Tengah Selatan", "Timor Tengah Utara",
    "Belu", "Alor", "Lembata", "Flores Timur", "Sikka", "Ende", "Ngada", "Manggarai",
    "Rote Ndao", "Manggarai Barat", "Sumba Tengah", "Sumba Barat Daya", "Nagekeo",
    "Manggarai Timur", "Sabu Raijua", "Malaka", "Kota Kupang",
]

EPPGBM_FILES = [
    (2022, "ntt_dalam_angka_2023.pdf", 320, 321),
    (2023, "ntt_dalam_angka_2024.pdf", 324, 325),
    (2024, "ntt_dalam_angka_2025.pdf", 321, 322),
    (2025, "ntt_dalam_angka_2026.pdf", 347, 348),
]


def _float_id(s: str) -> float | None:
    """Ambil angka desimal pertama: '9,0' -> 9.0, 'd 11.70' -> 11.7."""
    m = re.search(r"\d+(?:[.,]\d+)?", str(s))
    return float(m.group(0).replace(",", ".")) if m else None


def _int_digits(s: str) -> int | None:
    """Ambil digit saja: 'd i 13.750' -> 13750, '1 972' -> 1972, '–' -> None."""
    digits = re.sub(r"[^\d]", "", str(s))
    return int(digits) if digits else None


def _clean_kab_2021(label: str) -> str:
    """'KAB. E N D E' -> 'Ende', 'KOTA KUPANG' -> 'Kota Kupang'."""
    s = label.strip()
    if s.startswith("KAB. "):
        s = s[5:].strip()
        if re.fullmatch(r"(?:[A-Z] )+[A-Z]", s):
            s = s.replace(" ", "")
        return s.title()
    if s.startswith("KOTA "):
        return "Kota " + s[5:].title()
    return s.title()


def extract_ssgi_2021(ref_dir: Path = REF_DIR) -> pd.DataFrame:
    """SSGI 2021: grafik batang hlm. 82 (nilai urut naik, label urut naik)."""
    doc = pymupdf.open(ref_dir / "ssgi_2021_kabkota.pdf")
    lines = [l.strip() for l in doc[81].get_text().split("\n") if l.strip()]

    vals_line = next(
        l for l in lines if re.fullmatch(r"(?:\d{1,2}\.\d\s+){5,}\d{1,2}\.\d", l)
    )
    values = [float(x) for x in vals_line.split()]
    names = [_clean_kab_2021(l) for l in lines if l.startswith("KAB. ") or l.startswith("KOTA ")]

    assert len(values) == len(names) == 22, (len(values), len(names))
    assert set(names) == set(KAB_ORDER), set(names) ^ set(KAB_ORDER)

    df = pd.DataFrame({
        "tahun": 2021,
        "sumber": "SSGI 2021",
        "kabupaten_kota": names,
        "stunting_pct": values,
    })
    return df.sort_values("stunting_pct", ascending=False).reset_index(drop=True)


def extract_ssgi_2024(ref_dir: Path = REF_DIR) -> pd.DataFrame:
    """SSGI 2024: Tabel 4.61 TB/U NTT per kab/kota (PDF hal. 79). 21 kab/kota; Malaka belum ditampilkan."""
    doc = pymupdf.open(ref_dir / "ssgi_2024_dalam_angka.pdf")
    lines = [l.strip() for l in doc[78].get_text().split("\n") if l.strip()]
    i = lines.index("Sumba Barat")

    rows = []
    while i + 7 < len(lines) and lines[i] in KAB_ORDER:
        rows.append({
            "tahun": 2024,
            "sumber": "SSGI 2024",
            "kabupaten_kota": lines[i],
            "sangat_pendek_pct": _float_id(lines[i + 1]),
            "sangat_pendek_ci95": lines[i + 2],
            "pendek_pct": _float_id(lines[i + 3]),
            "pendek_ci95": lines[i + 4],
            "normal_pct": _float_id(lines[i + 5]),
            "normal_ci95": lines[i + 6],
            "n_sampel": _int_digits(lines[i + 7]),
        })
        i += 8

    df = pd.DataFrame(rows)
    assert len(df) == 21, len(df)
    assert "Malaka" not in set(df["kabupaten_kota"])
    df["stunting_pct"] = (df["sangat_pendek_pct"] + df["pendek_pct"]).round(1)
    df = df[["tahun", "sumber", "kabupaten_kota", "sangat_pendek_pct", "sangat_pendek_ci95",
             "pendek_pct", "pendek_ci95", "normal_pct", "normal_ci95", "stunting_pct", "n_sampel"]]
    return df.sort_values("stunting_pct", ascending=False).reset_index(drop=True)


def extract_ssgi_2024_provinsi(ref_dir: Path = REF_DIR) -> pd.DataFrame:
    """SSGI 2024: Tabel 4.3 TB/U menurut provinsi (PDF hal. 47) -> baris NTT."""
    doc = pymupdf.open(ref_dir / "ssgi_2024_dalam_angka.pdf")
    lines = [l.strip() for l in doc[46].get_text().split("\n") if l.strip()]
    i = lines.index("Nusa Tenggara Timur")
    row = {
        "tahun": 2024,
        "sumber": "SSGI 2024",
        "wilayah": "Nusa Tenggara Timur",
        "sangat_pendek_pct": _float_id(lines[i + 1]),
        "pendek_pct": _float_id(lines[i + 3]),
        "normal_pct": _float_id(lines[i + 5]),
        "n_sampel": _int_digits(lines[i + 7]),
    }
    row["stunting_pct"] = round(row["sangat_pendek_pct"] + row["pendek_pct"], 1)
    return pd.DataFrame([row])


def _table_rows(doc: pymupdf.Document, page_no: int) -> list[list[str]]:
    """Ekstrak baris tabel dari satu halaman PDF (1-based)."""
    page = doc[page_no - 1]
    with contextlib.redirect_stdout(io.StringIO()):
        tables = page.find_tables().tables
    rows = []
    for t in tables:
        for r in t.extract():
            rows.append([("" if c is None else str(c).replace("\n", " ").strip()) for c in r])
    return rows


def _eppgbm_pct_2022(doc: pymupdf.Document, page_no: int) -> list[tuple[int, float]]:
    """Halaman persentase edisi 2023: pasangan (total_stunting, persen) urut sesuai KAB_ORDER."""
    text = doc[page_no - 1].get_text()
    pairs = re.findall(r"(\d[\d ]{1,6})\n(\d{1,2},\d)\n", text)
    pairs = [(_int_digits(a), _float_id(b)) for a, b in pairs]
    assert len(pairs) == 22, len(pairs)
    return pairs


def extract_eppgbm(ref_dir: Path = REF_DIR) -> pd.DataFrame:
    """Data e-PPGBM (Dinas Kesehatan NTT) per kab/kota 2022-2025 dari NTT Dalam Angka."""
    frames = []
    for year, fname, p_counts, p_pct in EPPGBM_FILES:
        doc = pymupdf.open(ref_dir / fname)

        # hitungan: sangat pendek, pendek, normal, tinggi (urut KAB_ORDER)
        counts = []
        for r in _table_rows(doc, p_counts):
            if len(r) < 5 or r[0].startswith("(") or "Nusa Tenggara Timur" in r[0]:
                continue
            vals = [_int_digits(r[c]) for c in range(1, 5)]
            if all(v is not None for v in vals[:3]) and (vals[3] is not None or "–" in r[4]):
                vals[3] = vals[3] or 0  # '–' pada kolom Tinggi (Sabu Raijua 2023) dihitung 0
                counts.append(vals)
        assert len(counts) == 22, (year, len(counts))

        # persentase tercetak: (total stunting, persen)
        if year == 2022:
            # Edisi 2023: label baris bergeser satu; persen diambil dari teks halaman
            pct_pairs = _eppgbm_pct_2022(doc, p_pct)
        else:
            pct_pairs = []
            for r in _table_rows(doc, p_pct):
                if len(r) < 3 or r[0].startswith("(") or "Nusa Tenggara Timur" in r[0]:
                    continue
                total = _int_digits(r[1])
                if total is None or not re.search(r"\d", r[2]):
                    continue
                pct_pairs.append((total, _float_id(r[2])))
            assert len(pct_pairs) == 22, (year, len(pct_pairs))

        for kab, (sp, pd_, nm, tg), (tot_printed, pct_printed) in zip(KAB_ORDER, counts, pct_pairs):
            total_stunting = sp + pd_
            total_balita = sp + pd_ + nm + tg
            frames.append({
                "tahun": year,
                "sumber": "e-PPGBM (Dinkes NTT via BPS NTT)",
                "kabupaten_kota": kab,
                "sangat_pendek": sp,
                "pendek": pd_,
                "normal": nm,
                "tinggi": tg,
                "total_balita_ukur": total_balita,
                "total_stunting": total_stunting,
                "persentase_tercetak": pct_printed,
                "persentase_hitung": round(total_stunting / total_balita * 100, 2),
                "total_stunting_tercetak": tot_printed,
            })

    df = pd.DataFrame(frames)
    # Selisih maksimal 1 (3 kab. 2025: total tercetak 1 lebih kecil dari jumlah komponen)
    assert (df["total_stunting"] - df["total_stunting_tercetak"]).abs().le(1).all(), (
        df[(df["total_stunting"] - df["total_stunting_tercetak"]).abs() > 1]
    )
    return df


def extract_provinsi(eppgbm: pd.DataFrame, ssgi24_prov: pd.DataFrame) -> pd.DataFrame:
    """Ringkasan level provinsi NTT dari berbagai sumber (untuk pembanding)."""
    rows = [
        {"sumber": "SSGI 2021", "tahun": 2021, "stunting_pct_tercetak": 37.8,
         "stunting_pct_hitung": None, "catatan": "Buku Saku SSGI 2021 hlm. 82 (batang NTT)"},
        {"sumber": "SSGI 2024", "tahun": 2024,
         "stunting_pct_tercetak": float(ssgi24_prov.loc[0, "stunting_pct"]),
         "stunting_pct_hitung": None, "catatan": "Tabel 4.3 SSGI 2024"},
    ]
    printed = {2022: 17.7, 2023: 15.2, 2024: 15.2, 2025: 20.07}
    notes = {
        2022: "Tabel 4.2.19 NTT Dalam Angka 2023",
        2023: "Tabel 4.2.21 NTT Dalam Angka 2024",
        2024: ("Tabel 4.2.21 NTT Dalam Angka 2025. Persentase NTT tercetak 15,20 TIDAK konsisten "
               "dengan jumlah kolom (16,92); kemungkinan salah salin dari edisi 2023"),
        2025: "Tabel 4.2.22 NTT Dalam Angka 2026",
    }
    for y, g in eppgbm.groupby("tahun"):
        tot_s = g["total_stunting"].sum()
        tot_n = g["total_balita_ukur"].sum()
        rows.append({
            "sumber": "e-PPGBM (Dinkes NTT via BPS NTT)", "tahun": int(y),
            "stunting_pct_tercetak": printed[int(y)],
            "stunting_pct_hitung": round(tot_s / tot_n * 100, 2),
            "catatan": notes[int(y)],
        })
    return pd.DataFrame(rows).sort_values(["tahun", "sumber"]).reset_index(drop=True)


def build_all(ref_dir: Path = REF_DIR, out_dir: Path = OUT_DIR) -> dict[str, pd.DataFrame]:
    """Jalankan semua ekstraksi, simpan CSV, kembalikan dict DataFrame."""
    ssgi21 = extract_ssgi_2021(ref_dir)
    ssgi24 = extract_ssgi_2024(ref_dir)
    ssgi24_prov = extract_ssgi_2024_provinsi(ref_dir)
    eppgbm = extract_eppgbm(ref_dir)
    provinsi = extract_provinsi(eppgbm, ssgi24_prov)

    out_dir.mkdir(parents=True, exist_ok=True)
    ssgi21.to_csv(out_dir / "stunting_ntt_ssgi_2021.csv", index=False)
    ssgi24.to_csv(out_dir / "stunting_ntt_ssgi_2024.csv", index=False)
    eppgbm.to_csv(out_dir / "stunting_ntt_eppgbm_2022_2025.csv", index=False)
    provinsi.to_csv(out_dir / "stunting_ntt_provinsi.csv", index=False)

    return {
        "ssgi_2021": ssgi21,
        "ssgi_2024": ssgi24,
        "ssgi_2024_provinsi": ssgi24_prov,
        "eppgbm": eppgbm,
        "provinsi": provinsi,
    }


if __name__ == "__main__":
    data = build_all()
    for name, df in data.items():
        print(f"{name}: {df.shape}")
    print(data["ssgi_2021"].head(3).to_string(index=False))
    print(data["ssgi_2024"].head(3).to_string(index=False))
    print(data["eppgbm"].head(3).to_string(index=False))
    print(data["provinsi"].to_string(index=False))

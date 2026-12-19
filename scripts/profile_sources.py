"""Profile the CEEI and BC Stats Excel workbooks without modifying them."""

from __future__ import annotations

import argparse
import math
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime
from numbers import Real
from pathlib import Path
from typing import Any, Iterable

try:
    from openpyxl import load_workbook
except ImportError:
    print(
        "Missing dependency: openpyxl. Install it with "
        "`python -m pip install -r requirements.txt`.",
        file=sys.stderr,
    )
    raise SystemExit(2)


YEAR_MIN = 1900
YEAR_MAX = 2100
# Stop reading a sheet after this many consecutive empty rows. Some sheets
# (e.g. FBC PPRO) report ~1M rows because formatting extends past the data.
BLANK_RUN_STOP = 100
# Relative tolerance used when comparing a regional-district row to child sums.
SUM_TOLERANCE = 0.001
HEADER_TOKENS = {
    "YEAR",
    "SOURCE",
    "DATA SOURCE ID",
    "ORG UNIT",
    "ORG NAME",
    "ORG PART",
    "ENERGY TYPE",
    "ENERGY UNIT",
    "SUB SECTOR",
    "CONSUMPTION TOTAL",
    "CONNECTION TOTAL",
    "EMISSIONS",
    "SGC",
    "NAME",
    "AREA TYPE",
}
LONG_SHEET_KEYS = {"YEAR", "SOURCE", "ORG UNIT"}
VALUE_TOKENS = ("CONSUMPTION", "EMISSION", "CONNECTION")


# --------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------


def clean(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()


def is_blank(value: Any) -> bool:
    return value is None or (isinstance(value, str) and not value.strip())


def normalized_label(value: Any) -> str:
    text = unicodedata.normalize("NFKD", clean(value))
    text = "".join(char for char in text if not unicodedata.combining(char))
    text = re.sub(r"[^\w]+", " ", text.casefold())
    return " ".join(text.split())


def normalized_header(value: Any) -> str:
    return re.sub(r"[^A-Z0-9]+", " ", clean(value).upper()).strip()


def year_number(value: Any) -> int | None:
    if isinstance(value, bool):
        return None
    if isinstance(value, Real):
        if not math.isfinite(float(value)) or not float(value).is_integer():
            return None
        number = int(value)
    else:
        text = clean(value)
        if not re.fullmatch(r"\d{4}", text):
            return None
        number = int(text)
    if not YEAR_MIN <= number <= YEAR_MAX:
        return None
    return number


def code_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, bool):
        return str(value)
    if isinstance(value, Real) and math.isfinite(float(value)) and float(value).is_integer():
        return str(int(value))
    return clean(value)


def number(value: Any) -> float | None:
    """Numeric cell value, or None. Blanks are nulls, never zero."""
    if isinstance(value, Real) and not isinstance(value, bool) and math.isfinite(float(value)):
        return float(value)
    return None


def numeric_text(value: str) -> bool:
    try:
        return math.isfinite(float(value.replace(",", "")))
    except (TypeError, ValueError, OverflowError):
        return False


def fmt(value: float | None) -> str:
    return "—" if value is None else f"{value:,.2f}"


def show(value: Any) -> str:
    """Numbers formatted, blanks as 'null', anything else as its raw text."""
    if is_blank(value):
        return "null"
    parsed = number(value)
    return fmt(parsed) if parsed is not None else repr(clean(value))


def close(a: float, b: float) -> bool:
    return abs(a - b) <= max(1e-6, SUM_TOLERANCE * max(abs(a), abs(b)))


def year_span(years: Iterable[int]) -> str:
    """Compact year list: 2007, 2010, 2012–2022."""
    parts: list[str] = []
    start = prev = None
    for year in sorted(set(years)):
        if start is None:
            start = prev = year
        elif year == prev + 1:
            prev = year
        else:
            parts.append(str(start) if start == prev else f"{start}–{prev}")
            start = prev = year
    if start is not None:
        parts.append(str(start) if start == prev else f"{start}–{prev}")
    return ", ".join(parts)


def code_sort_key(code: str) -> str:
    return code.zfill(10)


def markdown_cell(value: Any) -> str:
    text = clean(value).replace("|", r"\|").replace("\r", " ").replace("\n", " ")
    return text if text else "—"


def markdown_table(headers: list[str], rows: Iterable[Iterable[Any]]) -> str:
    lines = [
        "| " + " | ".join(markdown_cell(value) for value in headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(markdown_cell(value) for value in row) + " |")
    return "\n".join(lines)


def get(record: dict[str, Any], *names: str) -> Any:
    for name in names:
        key = normalized_header(name)
        if key in record:
            return record[key]
        if key == "EMISSIONS":
            matching_keys = [field for field in record if field.startswith("EMISSIONS ")]
            if matching_keys:
                return record[matching_keys[0]]
    return None


# --------------------------------------------------------------------------
# Reading
# --------------------------------------------------------------------------


def choose_header(ws: Any, limit: int = 30) -> tuple[int, list[Any]]:
    best_row = 1
    best_values: list[Any] = []
    best_score = -1
    best_nonempty = -1

    for row_number, values in enumerate(
        ws.iter_rows(min_row=1, max_row=min(limit, ws.max_row or limit), values_only=True),
        start=1,
    ):
        labels = {normalized_header(value) for value in values if clean(value)}
        score = len(labels & HEADER_TOKENS)
        nonempty = sum(bool(clean(value)) for value in values)
        if score > best_score or (score == best_score and nonempty > best_nonempty):
            best_row = row_number
            best_values = list(values)
            best_score = score
            best_nonempty = nonempty

    return best_row, best_values


def find_column(headers: list[Any], *names: str) -> int | None:
    normalized = [normalized_header(value) for value in headers]
    wanted = {normalized_header(name) for name in names}
    for index, value in enumerate(normalized):
        if value in wanted:
            return index
    return None


def read_records(ws: Any, header_row: int, headers: list[str]) -> list[dict[str, Any]]:
    """Read data rows as dicts keyed by normalized header; stop at a long blank run."""
    header_map = {normalized_header(value): index for index, value in enumerate(headers) if value}
    records: list[dict[str, Any]] = []
    blank_run = 0
    for row_number, values in enumerate(
        ws.iter_rows(min_row=header_row + 1, values_only=True),
        start=header_row + 1,
    ):
        if all(is_blank(value) for value in values):
            blank_run += 1
            if blank_run >= BLANK_RUN_STOP:
                break
            continue
        blank_run = 0
        record = {
            key: (values[index] if index < len(values) else None)
            for key, index in header_map.items()
        }
        record["_row"] = row_number
        records.append(record)
    return records


LongSheets = dict[str, tuple[list[str], list[dict[str, Any]]]]


def read_long_sheets(path: Path) -> LongSheets:
    """All CEEI sheets in long format (YEAR, SOURCE, ORG_UNIT columns), Combined included."""
    workbook = load_workbook(path, read_only=True, data_only=True)
    sheets: LongSheets = {}
    try:
        for ws in workbook.worksheets:
            header_row, raw_headers = choose_header(ws)
            headers = [clean(value) for value in raw_headers]
            keys = {normalized_header(value) for value in headers if value}
            if not LONG_SHEET_KEYS <= keys:
                continue
            sheets[ws.title] = (headers, read_records(ws, header_row, headers))
    finally:
        workbook.close()
    if "Combined" not in sheets:
        raise ValueError(f"{path.name} has no long-format 'Combined' sheet.")
    return sheets


def read_stats(path: Path) -> list[dict[str, Any]]:
    workbook = load_workbook(path, read_only=True, data_only=True)
    areas: list[dict[str, Any]] = []
    try:
        if "Mun-RD" not in workbook.sheetnames:
            raise ValueError(f"{path.name} has no 'Mun-RD' sheet.")
        ws = workbook["Mun-RD"]
        header_row, headers = choose_header(ws)
        code_column = find_column(headers, "SGC")
        name_column = find_column(headers, "Name")
        type_column = find_column(headers, "Area Type")
        if code_column is None or name_column is None or type_column is None:
            raise ValueError(
                f"Could not find SGC, Name, and Area Type columns in {path.name} / Mun-RD."
            )

        for row_number, values in enumerate(
            ws.iter_rows(min_row=header_row + 1, values_only=True),
            start=header_row + 1,
        ):
            code = values[code_column] if code_column < len(values) else None
            name = values[name_column] if name_column < len(values) else None
            area_type = values[type_column] if type_column < len(values) else None
            if clean(name):
                areas.append(
                    {
                        "workbook": path.name,
                        "row": row_number,
                        "code": code_text(code),
                        "name": clean(name),
                        "area_type": clean(area_type).upper(),
                    }
                )
    finally:
        workbook.close()
    return areas


# --------------------------------------------------------------------------
# 1. Structure
# --------------------------------------------------------------------------


def workbook_structure(path: Path) -> list[dict[str, Any]]:
    workbook = load_workbook(path, read_only=True, data_only=True)
    results: list[dict[str, Any]] = []
    try:
        for ws in workbook.worksheets:
            header_row, headers = choose_header(ws)
            header_years = sorted(
                {
                    parsed
                    for value in headers
                    if (parsed := year_number(value)) is not None
                }
            )
            year_column = find_column(headers, "YEAR")
            row_years: set[int] = set()
            if year_column is not None:
                max_sample_row = min(ws.max_row or 0, header_row + 200)
                for values in ws.iter_rows(
                    min_row=header_row + 1,
                    max_row=max_sample_row,
                    min_col=year_column + 1,
                    max_col=year_column + 1,
                    values_only=True,
                ):
                    parsed = year_number(values[0])
                    if parsed is not None:
                        row_years.add(parsed)

            if header_years and row_years:
                orientation = "years in rows and columns"
            elif header_years:
                orientation = "years in columns"
            elif year_column is not None:
                orientation = "years in rows"
            else:
                orientation = "no year field/header detected"

            scan_limit = ws.max_row or header_row
            if scan_limit > 10_000:
                scan_limit = min(scan_limit, max(header_row + 199, 200))
            note_rows: list[str] = []
            note_count = 0
            keywords = re.compile(r"\b(note|notes|total|subtotal|suppressed)\b", re.I)
            for row_number, values in enumerate(
                ws.iter_rows(
                    min_row=header_row + 1,
                    max_row=scan_limit,
                    values_only=True,
                ),
                start=header_row + 1,
            ):
                matches = [
                    clean(value)[:120]
                    for value in values
                    if isinstance(value, str) and keywords.search(value)
                ]
                if matches:
                    note_count += 1
                    if len(note_rows) < 5:
                        note_rows.append(f"{row_number}: {'; '.join(matches[:3])}")

            results.append(
                {
                    "workbook": path.name,
                    "sheet": ws.title,
                    "rows": ws.max_row,
                    "columns": ws.max_column,
                    "header_row": header_row,
                    "headers": [clean(value) for value in headers if clean(value)],
                    "orientation": orientation,
                    "years": header_years or sorted(row_years),
                    "keyword_scan_rows": scan_limit - header_row,
                    "keyword_count": note_count,
                    "keyword_examples": note_rows,
                }
            )
    finally:
        workbook.close()
    return results


def long_sheet_overview(long_sheets: LongSheets) -> list[list[Any]]:
    rows = []
    for sheet, (_, records) in long_sheets.items():
        years = [y for r in records if (y := year_number(get(r, "YEAR"))) is not None]
        sources = Counter(clean(get(r, "SOURCE")) or "(blank)" for r in records)
        rows.append(
            [
                sheet,
                len(records),
                len(records) - len(years),
                year_span(years),
                ", ".join(f"{s} ({n})" for s, n in sources.most_common(6))
                + (" …" if len(sources) > 6 else ""),
            ]
        )
    return rows


def non_year_rows(records: list[dict[str, Any]]) -> list[list[Any]]:
    return [
        [
            record["_row"],
            "; ".join(
                f"{key}={clean(value)[:60]}"
                for key, value in record.items()
                if key != "_row" and clean(value)
            )
            or "(all mapped columns empty)",
        ]
        for record in records
        if year_number(get(record, "YEAR")) is None
    ]


def combined_vs_sheets(long_sheets: LongSheets) -> tuple[list[list[Any]], list[list[Any]]]:
    """Compare Combined row counts per SOURCE (and SOURCE/YEAR) with each other sheet."""

    def counts(records: list[dict[str, Any]], with_year: bool) -> Counter:
        result: Counter = Counter()
        for record in records:
            year = year_number(get(record, "YEAR"))
            if year is None:
                continue
            source = clean(get(record, "SOURCE")) or "(blank)"
            result[(source, year) if with_year else source] += 1
        return result

    by_source: list[list[Any]] = []
    mismatches: list[list[Any]] = []
    for with_year in (False, True):
        combined = counts(long_sheets["Combined"][1], with_year)
        others = {
            name: counts(records, with_year)
            for name, (_, records) in long_sheets.items()
            if name != "Combined"
        }
        keys = set(combined).union(*others.values())
        for key in sorted(keys, key=str):
            sheet_counts = [(name, c[key]) for name, c in others.items() if c.get(key)]
            exact = [name for name, n in sheet_counts if n == combined.get(key, 0)]
            if not with_year:
                by_source.append(
                    [
                        key,
                        combined.get(key, 0),
                        "; ".join(f"{name}={n}" for name, n in sheet_counts) or "—",
                        ", ".join(exact) or "no single sheet matches",
                    ]
                )
            elif not exact:
                mismatches.append(
                    [
                        key[0],
                        key[1],
                        combined.get(key, 0),
                        "; ".join(f"{name}={n}" for name, n in sheet_counts) or "—",
                    ]
                )
    return by_source, mismatches


# --------------------------------------------------------------------------
# 2. Geography
# --------------------------------------------------------------------------


def _sum_field(records: list[dict[str, Any]], field: str) -> float | None:
    values = [number(get(record, field)) for record in records]
    present = [value for value in values if value is not None]
    return sum(present) if present else None


def _pattern(rd: float | None, mun: float | None, uninc: float | None) -> str:
    if rd is None:
        return "no RD row"
    if mun is None and uninc is None:
        return "no child rows"
    if close(rd, (mun or 0) + (uninc or 0)):
        return "RD = munis + uninc (total)"
    if uninc is not None and close(rd, uninc):
        return "RD = uninc only (remainder)"
    if close(rd, mun or 0):
        return "RD = munis only"
    return "neither"


def geography_check(records: list[dict[str, Any]], rd_name: str | None, year: int | None) -> list[str]:
    if not rd_name or year is None:
        return ["Not calculated: pass `--rd` and `--rd-year`."]

    wanted = normalized_label(rd_name)
    rd_codes = sorted(
        {
            code
            for record in records
            if (code := code_text(get(record, "ORG UNIT"))).startswith("10059")
            and normalized_label(get(record, "ORG NAME")) == wanted
        }
    )
    if len(rd_codes) != 1:
        return [
            f"Expected one regional-district code (10059xx) named `{rd_name}`; "
            f"found: {', '.join(rd_codes) or 'none'}."
        ]
    rd_code = rd_codes[0]
    cd = rd_code[-2:]
    uninc_code = "20059" + cd
    mun_pattern = re.compile(rf"59{cd}\d{{3}}")

    groups: dict[tuple[str, ...], dict[str, list[dict[str, Any]]]] = defaultdict(
        lambda: {"rd": [], "uninc": [], "mun": []}
    )
    wrong_parent: set[tuple[str, str]] = set()
    for record in records:
        if year_number(get(record, "YEAR")) != year:
            continue
        unit = code_text(get(record, "ORG UNIT"))
        if unit == rd_code:
            role = "rd"
        elif unit == uninc_code:
            role = "uninc"
        elif mun_pattern.fullmatch(unit):
            role = "mun"
            if code_text(get(record, "ORG PART")) != rd_code:
                wrong_parent.add((unit, clean(get(record, "ORG NAME"))))
        else:
            continue
        key = (
            clean(get(record, "SOURCE")),
            clean(get(record, "ENERGY TYPE")),
            clean(get(record, "ENERGY UNIT")),
            clean(get(record, "SUB SECTOR")),
        )
        groups[key][role].append(record)

    if not groups:
        return [f"No rows found for RD code {rd_code} or its children in {year}."]

    section = [
        f"Regional district **{rd_name}** → CEEI `ORG_UNIT` **{rd_code}**; unincorporated row "
        f"`{uninc_code}`; municipalities `59{cd}xxx`. Year **{year}**. Children are identified by "
        "code, not by `ORG_PART` or name. Blank and non-numeric values are treated as null "
        "(excluded from sums, never counted as zero).",
        "",
        "Column guide: **Implied remainder** = RD − munis (what the unincorporated row should be "
        "*if the RD row is a total*). **Implied total** = RD + munis (the RD-wide total *if the RD "
        "row is only the remainder*). **RD − (munis + uninc)** is ≈ 0 when the RD row is a total. "
        f"Pattern tolerance: {SUM_TOLERANCE:.1%}.",
        "",
    ]
    for field, label in (("CONSUMPTION TOTAL", "Consumption"), ("EMISSIONS", "Emissions (tCO2e)")):
        rows = []
        patterns: Counter = Counter()
        for key, group in sorted(groups.items()):
            rd = _sum_field(group["rd"], field)
            mun = _sum_field(group["mun"], field)
            uninc = _sum_field(group["uninc"], field)
            pattern = _pattern(rd, mun, uninc)
            patterns[pattern] += 1
            rows.append(
                [
                    *key,
                    len(group["rd"]),
                    fmt(rd),
                    len(group["mun"]),
                    fmt(mun),
                    fmt(uninc),
                    fmt(rd - (mun or 0) if rd is not None else None),
                    fmt(rd + (mun or 0) if rd is not None else None),
                    fmt(rd - (mun or 0) - (uninc or 0) if rd is not None else None),
                    pattern,
                ]
            )
        section += [
            f"### {label}",
            "",
            "Pattern counts: " + ", ".join(f"{p}: **{n}**" for p, n in patterns.most_common()),
            "",
            markdown_table(
                [
                    "Source",
                    "Fuel",
                    "Unit",
                    "Sector",
                    "RD rows",
                    "RD value",
                    "Muni rows",
                    "Muni sum",
                    "Uninc value",
                    "Implied remainder",
                    "Implied total",
                    "RD − (munis + uninc)",
                    "Pattern",
                ],
                rows,
            ),
            "",
        ]
    if wrong_parent:
        section.append(
            "Municipal rows whose `ORG_PART` is not the RD code: "
            + ", ".join(f"{name} ({unit})" for unit, name in sorted(wrong_parent))
            + "."
        )
    return section


# --------------------------------------------------------------------------
# 3. Names and codes
# --------------------------------------------------------------------------


def name_matching(
    ceei_records: list[dict[str, Any]],
    stats_by_file: dict[str, list[dict[str, Any]]],
) -> list[list[Any]]:
    ceei_names: dict[str, set[str]] = defaultdict(set)
    for record in ceei_records:
        name = clean(get(record, "ORG NAME"))
        if name:
            ceei_names[normalized_label(name)].add(name)

    unmatched_rows: list[list[Any]] = []
    for stats_file, areas in stats_by_file.items():
        stats_names: dict[str, set[str]] = defaultdict(set)
        for area in areas:
            stats_names[normalized_label(area["name"])].add(area["name"])
        unmatched_ceei = sorted(
            name for key, names in ceei_names.items() if key not in stats_names for name in names
        )
        unmatched_stats = sorted(
            name for key, names in stats_names.items() if key not in ceei_names for name in names
        )
        unmatched_rows.extend(
            [[stats_file, "CEEI only", name] for name in unmatched_ceei]
            + [[stats_file, "BC Stats only", name] for name in unmatched_stats]
        )
    return unmatched_rows


def ceei_to_sgc(org_unit: Any) -> str | None:
    """Candidate mapping from a CEEI ORG_UNIT to a BC Stats SGC (no leading zeros).

    59CDCSD -> CDCSD   (municipality, e.g. 5909052 -> 9052)
    10059CD -> CD000   (regional district, e.g. 1005915 -> 15000)
    20059CD -> CD999   (RD unincorporated areas, e.g. 2005923 -> 23999)
    """
    code = code_text(org_unit)
    if not re.fullmatch(r"\d{7}", code):
        return None
    if code.startswith("59"):
        return str(int(code[2:]))
    if code.startswith("10059"):
        return str(int(code[5:]) * 1000)
    if code.startswith("20059"):
        return str(int(code[5:]) * 1000 + 999)
    return None


def code_matching(
    ceei_records: list[dict[str, Any]],
    stats_by_file: dict[str, list[dict[str, Any]]],
) -> tuple[list[list[Any]], list[list[Any]], list[list[Any]], list[list[Any]]]:
    ceei: dict[str, tuple[str, set[str]]] = {}
    unmapped: Counter = Counter()
    for record in ceei_records:
        unit = code_text(get(record, "ORG UNIT"))
        if not unit:
            continue
        sgc = ceei_to_sgc(unit)
        name = clean(get(record, "ORG NAME"))
        if sgc is None:
            unmapped[(unit, name)] += 1
            continue
        ceei.setdefault(sgc, (unit, set()))[1].add(name)

    summary: list[list[Any]] = []
    detail: list[list[Any]] = []
    renames: list[list[Any]] = []
    for stats_file, areas in stats_by_file.items():
        stats = {area["code"]: area for area in areas if area["code"]}
        matched = set(ceei) & set(stats)
        only_ceei = set(ceei) - set(stats)
        only_stats = set(stats) - set(ceei)
        summary.append([stats_file, len(ceei), len(stats), len(matched), len(only_ceei), len(only_stats)])
        for sgc in sorted(only_ceei, key=code_sort_key):
            detail.append([stats_file, "CEEI only", ceei[sgc][0], sgc, ", ".join(sorted(ceei[sgc][1])), "—"])
        for sgc in sorted(only_stats, key=code_sort_key):
            detail.append([stats_file, "BC Stats only", "—", sgc, stats[sgc]["name"], stats[sgc]["area_type"]])
        for sgc in sorted(matched, key=code_sort_key):
            names = ceei[sgc][1]
            if normalized_label(stats[sgc]["name"]) not in {normalized_label(n) for n in names}:
                renames.append(
                    [stats_file, ceei[sgc][0], sgc, ", ".join(sorted(names)), stats[sgc]["name"]]
                )
    unmapped_rows = [[unit, name, n] for (unit, name), n in sorted(unmapped.items())]
    return summary, detail, renames, unmapped_rows


def org_unit_variants(records: list[dict[str, Any]]) -> list[list[Any]]:
    """ORG_UNIT codes that appear with more than one (ORG_NAME, ORG_PART) pair."""
    seen: dict[str, dict[tuple[str, str], set[int]]] = defaultdict(lambda: defaultdict(set))
    for record in records:
        unit = code_text(get(record, "ORG UNIT"))
        year = year_number(get(record, "YEAR"))
        if unit and year is not None:
            seen[unit][(clean(get(record, "ORG NAME")), code_text(get(record, "ORG PART")))].add(year)
    rows = []
    for unit, variants in sorted(seen.items()):
        if len(variants) > 1:
            rows.append(
                [
                    unit,
                    "; ".join(
                        f"{name} / part {part} ({year_span(years)})"
                        for (name, part), years in sorted(variants.items())
                    ),
                ]
            )
    return rows


# --------------------------------------------------------------------------
# 4–6. Time, values, categories
# --------------------------------------------------------------------------


def years_by_sector_fuel(records: list[dict[str, Any]]) -> list[list[Any]]:
    years: dict[tuple[str, str, str], set[int]] = defaultdict(set)
    for record in records:
        year = year_number(get(record, "YEAR"))
        if year is None:
            continue
        key = (
            clean(get(record, "SUB SECTOR")) or "(blank)",
            clean(get(record, "ENERGY TYPE")) or "(blank)",
            clean(get(record, "ENERGY UNIT")) or "(blank)",
        )
        years[key].add(year)
    return [
        [sector, fuel, unit, year_span(values)]
        for (sector, fuel, unit), values in sorted(years.items())
    ]


def summarize_values(long_sheets: LongSheets) -> tuple[list[list[Any]], int]:
    """Per sheet/value field: blank (null), zero, numeric text, Excel errors, other text."""
    rows: list[list[Any]] = []
    clean_fields = 0
    for sheet, (headers, records) in long_sheets.items():
        fields = [h for h in headers if h and any(t in normalized_header(h) for t in VALUE_TOKENS)]
        for field in dict.fromkeys(fields):
            key = normalized_header(field)
            blank = zero = numeric_text_count = errors = 0
            other: Counter = Counter()
            blank_sources: Counter = Counter()
            for record in records:
                value = record.get(key)
                if is_blank(value):
                    blank += 1
                    blank_sources[clean(get(record, "SOURCE")) or "(blank)"] += 1
                elif isinstance(value, bool):
                    other[str(value)] += 1
                elif isinstance(value, Real):
                    zero += value == 0
                elif isinstance(value, str):
                    text = value.strip()
                    if text.startswith("#"):
                        errors += 1
                        other[text] += 1
                    elif numeric_text(text):
                        numeric_text_count += 1
                    else:
                        other[text] += 1
                else:
                    other[type(value).__name__] += 1
            other_count = sum(other.values()) - errors
            if not (blank or zero or numeric_text_count or errors or other_count):
                clean_fields += 1
                continue
            rows.append(
                [
                    sheet,
                    field,
                    len(records),
                    blank,
                    zero,
                    numeric_text_count,
                    errors,
                    other_count,
                    ", ".join(f"{v!r} ({n})" for v, n in other.most_common(4)) or "—",
                    ", ".join(f"{s} ({n})" for s, n in blank_sources.most_common(4)) or "—",
                ]
            )
    return rows, clean_fields


def label_variations(records: list[dict[str, Any]]) -> list[list[Any]]:
    categories = ("SUB SECTOR", "ENERGY TYPE", "ENERGY UNIT")
    by_category_year: dict[tuple[str, int], set[str]] = defaultdict(set)
    for record in records:
        year = year_number(get(record, "YEAR"))
        if year is None:
            continue
        for category in categories:
            value = clean(get(record, category))
            if value:
                by_category_year[(category, year)].add(value)
    return [
        [category, year, ", ".join(sorted(values)), len(values)]
        for (category, year), values in sorted(by_category_year.items())
    ]


# --------------------------------------------------------------------------
# 7. Reconciliation
# --------------------------------------------------------------------------


def _row_key(record: dict[str, Any]) -> tuple[Any, ...]:
    return (
        year_number(get(record, "YEAR")),
        clean(get(record, "SOURCE")),
        code_text(get(record, "ORG UNIT")),
        clean(get(record, "ENERGY TYPE")),
        clean(get(record, "ENERGY UNIT")),
        clean(get(record, "SUB SECTOR")),
    )


def reconciliation_section(
    long_sheets: LongSheets,
    community: str | None,
    year: int | None,
) -> list[str]:
    records = long_sheets["Combined"][1]
    if not community or year is None:
        candidates = sorted(
            {
                clean(get(record, "ORG NAME"))
                for record in records
                if clean(get(record, "ORG NAME")) and year_number(get(record, "YEAR")) is not None
            }
        )
        sample = ", ".join(candidates[:12]) or "no communities found"
        return [
            "Not calculated: choose an exact community and year with "
            "`--reconcile-community` and `--reconcile-year`.",
            f"Example community names to choose from: {sample}.",
        ]

    wanted_name = normalized_label(community)
    matches = [
        record
        for record in records
        if normalized_label(get(record, "ORG NAME")) == wanted_name
        and year_number(get(record, "YEAR")) == year
    ]
    if not matches:
        return [f"No exact normalized CEEI community name `{community}` was found for {year}."]

    wanted_keys = {_row_key(record) for record in matches}
    in_sheets: dict[tuple[Any, ...], list[str]] = defaultdict(list)
    for sheet, (_, sheet_records) in long_sheets.items():
        if sheet == "Combined":
            continue
        for record in sheet_records:
            key = _row_key(record)
            if key in wanted_keys:
                in_sheets[key].append(
                    f"{sheet} r{record['_row']}: {show(get(record, 'CONSUMPTION TOTAL'))}"
                )

    rows = [
        [
            record["_row"],
            get(record, "SOURCE"),
            get(record, "ENERGY TYPE"),
            get(record, "ENERGY UNIT"),
            get(record, "SUB SECTOR"),
            show(get(record, "CONSUMPTION TOTAL")),
            show(get(record, "CONNECTION TOTAL")),
            show(get(record, "EMISSIONS")),
            "; ".join(in_sheets.get(_row_key(record), [])) or "not found",
        ]
        for record in matches
    ]
    return [
        f"Community: **{community}**; year: **{year}**; `Combined` rows: **{len(matches)}**.",
        "",
        "No rows are aggregated here — the hand calculation is yours. The last column shows the "
        "consumption value for the same year/source/code/fuel/unit/sector in each per-utility sheet, "
        "so you can check `Combined` against its source sheet.",
        "",
        markdown_table(
            [
                "Combined row",
                "Source",
                "Fuel",
                "Unit",
                "Sector",
                "Consumption",
                "Connections",
                "Emissions (tCO2e)",
                "Per-utility sheet consumption",
            ],
            rows,
        ),
    ]


# --------------------------------------------------------------------------
# Report
# --------------------------------------------------------------------------


def build_report(
    ceei_path: Path,
    stats_paths: list[Path],
    output_path: Path,
    rd_name: str | None,
    rd_year: int | None,
    reconcile_community: str | None,
    reconcile_year: int | None,
) -> str:
    structure: list[dict[str, Any]] = []
    for path in [ceei_path, *stats_paths]:
        structure.extend(workbook_structure(path))

    long_sheets = read_long_sheets(ceei_path)
    ceei_records = long_sheets["Combined"][1]
    stats_by_file = {path.name: read_stats(path) for path in stats_paths}
    unmatched = name_matching(ceei_records, stats_by_file)
    code_summary, code_detail, code_renames, code_unmapped = code_matching(ceei_records, stats_by_file)
    variants = org_unit_variants(ceei_records)
    by_source, source_year_mismatches = combined_vs_sheets(long_sheets)
    value_rows, clean_value_fields = summarize_values(long_sheets)

    report = [
        "# Excel source profile",
        "",
        f"Generated: {datetime.now().astimezone().isoformat(timespec='seconds')}",
        "",
        "Source workbooks were opened read-only. This report describes patterns; it does not define "
        "suppression semantics, a governed data grain, or a production join.",
        "",
        "## 1. Structure",
        "",
        markdown_table(
            [
                "Workbook",
                "Sheet",
                "Dimensions (Excel-reported)",
                "Header row (heuristic)",
                "Detected header labels",
                "Year orientation",
                "Years found",
                "Note/total keyword rows",
            ],
            [
                [
                    item["workbook"],
                    item["sheet"],
                    f"{item['rows']} rows × {item['columns']} cols",
                    item["header_row"],
                    ", ".join(item["headers"][:12])
                    + (" …" if len(item["headers"]) > 12 else ""),
                    item["orientation"],
                    year_span(item["years"]),
                    (
                        f"{item['keyword_count']} in scanned rows "
                        f"({item['keyword_scan_rows']} scanned)"
                    ),
                ]
                for item in structure
            ],
        ),
        "",
        "Header rows are heuristic candidates based on recognizable column labels. Keyword rows are "
        "a scan for note/total/suppression wording, not a definitive classification.",
        "",
        "### Candidate note/total rows",
        "",
        markdown_table(
            ["Workbook", "Sheet", "Sample row(s)"],
            [
                [item["workbook"], item["sheet"], "; ".join(item["keyword_examples"])]
                for item in structure
                if item["keyword_count"]
            ],
        ),
        "",
        "### CEEI long-format sheets (rows actually read)",
        "",
        f"Reading stops after {BLANK_RUN_STOP} consecutive empty rows, so these counts can be far "
        "below the Excel-reported dimensions.",
        "",
        markdown_table(
            ["Sheet", "Data rows", "Rows without a valid YEAR", "Years", "Top sources (rows)"],
            long_sheet_overview(long_sheets),
        ),
        "",
        "### `Combined` rows without a valid YEAR",
        "",
        markdown_table(["Excel row", "Non-empty values"], non_year_rows(ceei_records)),
        "",
        "### Is `Combined` the union of the per-utility sheets?",
        "",
        markdown_table(
            ["SOURCE", "Combined rows", "Rows in other sheets", "Sheets with an exact count match"],
            by_source,
        ),
        "",
        "SOURCE/YEAR combinations where no single sheet has the same row count as `Combined`:",
        "",
        markdown_table(
            ["SOURCE", "Year", "Combined rows", "Rows in other sheets"],
            source_year_mismatches,
        )
        if source_year_mismatches
        else "None.",
        "",
        "## 2. Geography arithmetic",
        "",
        *geography_check(ceei_records, rd_name, rd_year),
        "",
        "## 3. Name matching and code candidates",
        "",
        "### Names (exact after case/accent/punctuation/whitespace normalization)",
        "",
        markdown_table(["BC Stats workbook", "Direction", "Name"], unmatched),
        "",
        "### Codes: CEEI `ORG_UNIT` → BC Stats `SGC` (candidate rule)",
        "",
        "Rule tested: `59CDCSD → CDCSD` (municipality), `10059CD → CD000` (regional district), "
        "`20059CD → CD999` (unincorporated). BC Stats SGC has no leading zeros (e.g. `9052`). "
        "This is a candidate mapping inferred from the data, not a documented crosswalk.",
        "",
        markdown_table(
            [
                "BC Stats workbook",
                "CEEI codes mapped",
                "BC Stats codes",
                "Matched",
                "CEEI only",
                "BC Stats only",
            ],
            code_summary,
        ),
        "",
        markdown_table(
            ["BC Stats workbook", "Direction", "CEEI ORG_UNIT", "SGC", "Name", "BC Stats area type"],
            code_detail,
        ),
        "",
        "Code matches whose names differ (these pairs are what a name join would miss):",
        "",
        markdown_table(
            ["BC Stats workbook", "CEEI ORG_UNIT", "SGC", "CEEI name(s)", "BC Stats name"],
            code_renames,
        ),
        "",
        "CEEI codes the rule does not cover:",
        "",
        markdown_table(["ORG_UNIT", "ORG_NAME", "Rows"], code_unmapped),
        "",
        "### CEEI `ORG_UNIT` codes with more than one name or parent",
        "",
        markdown_table(["ORG_UNIT", "ORG_NAME / ORG_PART (years)"], variants) if variants else "None.",
        "",
        "## 4. Years by sector and fuel (`Combined`)",
        "",
        markdown_table(["Sector", "Fuel", "Unit", "Years"], years_by_sector_fuel(ceei_records)),
        "",
        "## 5. Values (all long-format sheets)",
        "",
        "Blank cells are counted as **null** (missing), never as zero. Excel errors (`#REF!`, "
        "`#N/A` …) are counted separately from other text.",
        "",
        markdown_table(
            [
                "Sheet",
                "Value field",
                "Rows",
                "Blank (null)",
                "Numeric zero",
                "Numeric-looking text",
                "Excel errors",
                "Other text",
                "Non-numeric examples",
                "Sources with blanks",
            ],
            value_rows,
        ),
        "",
        f"{clean_value_fields} other sheet/field combinations are fully numeric with no zeros "
        "or blanks and are not listed.",
        "",
        "## 6. Category labels by year (`Combined`)",
        "",
        markdown_table(
            ["Field", "Year", "Observed labels", "Label count"],
            label_variations(ceei_records),
        ),
        "",
        "## 7. Hand reconciliation",
        "",
        *reconciliation_section(long_sheets, reconcile_community, reconcile_year),
        "",
    ]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    text = "\n".join(report)
    output_path.write_text(text, encoding="utf-8")
    return text


def parse_args() -> argparse.Namespace:
    project_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=project_root / "data" / "raw",
        help="Folder containing the source .xlsx files (default: data/raw).",
    )
    parser.add_argument(
        "--ceei",
        type=Path,
        help="CEEI workbook path. Defaults to the expected workbook in --data-dir.",
    )
    parser.add_argument(
        "--bc-stats",
        type=Path,
        action="append",
        help="BC Stats workbook path; repeat to profile multiple versions.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=project_root / "reports" / "source_profile.md",
        help="Markdown report path (default: reports/source_profile.md).",
    )
    parser.add_argument("--rd", help="Regional district name for section 2, e.g. 'Metro Vancouver'.")
    parser.add_argument("--rd-year", type=int, help="Year for section 2.")
    parser.add_argument("--reconcile-community", help="Exact CEEI community name for section 7.")
    parser.add_argument("--reconcile-year", type=int, help="Year for section 7.")
    args = parser.parse_args()

    if bool(args.rd) != (args.rd_year is not None):
        parser.error("--rd and --rd-year must be supplied together.")
    if bool(args.reconcile_community) != (args.reconcile_year is not None):
        parser.error("--reconcile-community and --reconcile-year must be supplied together.")
    if args.ceei is None:
        candidates = sorted(
            p for p in args.data_dir.glob("*utilities_energy_and_emissions*.xlsx")
            if not p.name.startswith("~$")
        )
        if not candidates:
            parser.error(f"No CEEI workbook found in {args.data_dir}")
        args.ceei = candidates[0]
    if args.bc_stats is None:
        args.bc_stats = sorted(
            p for p in args.data_dir.glob("pop_municipal_subprov_areas*.xlsx")
            if not p.name.startswith("~$")
        )
        if not args.bc_stats:
            parser.error(f"No BC Stats workbook found in {args.data_dir}")
    return args


def main() -> int:
    args = parse_args()
    try:
        report = build_report(
            args.ceei,
            args.bc_stats,
            args.output,
            args.rd,
            args.rd_year,
            args.reconcile_community,
            args.reconcile_year,
        )
    except (OSError, ValueError) as error:
        print(f"Profiling failed: {error}", file=sys.stderr)
        return 1
    print(f"Report written to {args.output}")
    print(f"Report length: {len(report):,} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Runs the tools the model asks for. The schema guides the model; this code checks every argument.

Figures come only from MetricFlow (the governed metrics). The warehouse is read directly only to turn
a place name into the right filter.
"""
import csv
import difflib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent
DBT_DIR = ROOT / "ceei_dbt"
WAREHOUSE = ROOT / "data" / "warehouse.duckdb"
SOURCE_FILE = ("bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx "
               "(CEEI Buildings Data 2007-2022, Combined sheet)")

METRICS = {"consumption_utility", "emissions_utility", "consumption_per_connection"}
PLACE_TYPES = {"community", "region", "province"}
ENERGY_TYPES = {"ELEC", "NG", "PPRO", "RNG"}
SUB_SECTORS = {"Res", "CSMI", "MIXED"}
FIRST_YEAR, LAST_YEAR = 2007, 2022
YEARS_WITHOUT_DATA = {2008, 2009, 2011}
YEARS_WITH_DATA_TEXT = "2007, 2010 and 2012 to 2022"  # also in rule 2 of agent/prompts.py
COMMUNITY_LEVELS = ("municipality", "unincorporated", "unallocated")
SOURCE_LABEL = "CEEI Buildings Data 2007-2022"
METRIC_LABELS = {
    "consumption_utility": "utility-reported consumption",
    "emissions_utility": "utility-reported emissions",
    "consumption_per_connection": "utility-reported consumption per connection",
}


class ToolError(Exception):
    """A problem the model can act on. Its message goes back to the model."""


def _quote(value):
    return "'" + str(value).replace("'", "''") + "'"


def _dim(name):
    return "{{ Dimension('" + name + "') }}"


def _check_args(args):
    if not isinstance(args, dict):
        raise ToolError("Arguments must be a JSON object.")
    metric, place_type = args.get("metric"), args.get("place_type")
    energy_type, sub_sector = args.get("energy_type"), args.get("sub_sector")
    years, place_name = args.get("years"), args.get("place_name")
    if metric not in METRICS:
        raise ToolError(f"metric must be one of {sorted(METRICS)}.")
    if place_type not in PLACE_TYPES:
        raise ToolError(f"place_type must be one of {sorted(PLACE_TYPES)}.")
    if energy_type not in ENERGY_TYPES:
        raise ToolError(f"energy_type is required and must be one of {sorted(ENERGY_TYPES)}; "
                        "kWh and GJ can't be added, so each energy type is looked up separately.")
    if sub_sector is not None and sub_sector not in SUB_SECTORS:
        raise ToolError(f"sub_sector must be one of {sorted(SUB_SECTORS)}, or left out for all sub-sectors.")
    if place_type != "province" and not place_name:
        raise ToolError("place_name is required for a community or region.")
    if not isinstance(years, list) or not years or not all(isinstance(y, int) for y in years):
        raise ToolError("years must be a non-empty list of whole years.")
    out_of_range = sorted(y for y in years if not FIRST_YEAR <= y <= LAST_YEAR)
    if out_of_range:
        raise ToolError(f"CEEI data covers {FIRST_YEAR}-{LAST_YEAR} only; {out_of_range} can't be answered "
                        "(a year after 2022 would be a forecast). Don't substitute another year.")
    return metric, place_type, place_name, energy_type, sub_sector, sorted(set(years))


def _resolve_place(place_type, place_name):
    """Returns (where filter or None, canonical name). Closes the connection before MetricFlow runs."""
    if place_type == "province":
        return None, "British Columbia"
    levels = COMMUNITY_LEVELS if place_type == "community" else ("region",)
    with duckdb.connect(str(WAREHOUSE), read_only=True) as con:
        rows = con.execute(
            f"select org_unit, org_name from main.dim_org_unit where level in ({', '.join('?' * len(levels))})",
            list(levels)).fetchall()
    exact = [r for r in rows if r[1].lower() == place_name.strip().lower()]
    if not exact:
        close = difflib.get_close_matches(place_name, [r[1] for r in rows], n=3, cutoff=0.6)
        hint = f" Closest CEEI names: {close}." if close else ""
        raise ToolError(f"No {place_type} named {place_name!r} in CEEI.{hint} Don't guess a different place.")
    code, name = exact[0]
    if place_type == "community":
        return f"{_dim('org_unit__org_name')} = {_quote(name)}", name
    return f"{_dim('org_unit__parent_org_unit')} = {_quote(code)}", name


def _mf_query(metrics, group_by, wheres, years):
    """Runs one MetricFlow query and returns its rows as dicts."""
    env = dict(os.environ)
    if "DBT_PROFILES_DIR" not in env:
        # Locally: your own profile in ~/.dbt. Deployed: the repo's deploy profile (no raw attach).
        local = Path.home() / ".dbt"
        env["DBT_PROFILES_DIR"] = str(local if (local / "profiles.yml").exists() else ROOT / "deploy")
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "result.csv"
        cmd = [sys.executable, "-m", "dbt_metricflow.cli.main", "query",
               "--metrics", ",".join(metrics), "--group-by", ",".join(group_by),
               "--start-time", f"{min(years)}-01-01", "--end-time", f"{max(years)}-12-31",
               "--csv", str(out), "--quiet"]
        for w in wheres:
            cmd += ["--where", w]
        run = subprocess.run(cmd, cwd=DBT_DIR, env=env, capture_output=True, text=True, timeout=180)
        if run.returncode != 0:
            raise RuntimeError(f"MetricFlow query failed: {(run.stderr or run.stdout)[-800:]}")
        if not out.exists():  # MetricFlow writes no CSV when the query returns no rows
            return []
        with open(out, newline="") as f:
            return list(csv.DictReader(f))


def _num(value):
    return None if value in (None, "") else round(float(value), 4)


def _display(metric, value, unit):
    """Rounded value for the answer. Electricity totals in GWh (1 GWh = 1,000,000 kWh); the exact value stays in the result."""
    if value is None:
        return None, unit
    if unit == "kWh" and metric != "consumption_per_connection":
        return round(value / 1_000_000, 1), "GWh"
    return (round(value) if abs(value) >= 100 else round(value, 1)), unit


def run_get_metric(args):
    metric, place_type, place_name, energy_type, sub_sector, years = _check_args(args)
    place_where, canonical = _resolve_place(place_type, place_name)
    wheres = [f"{_dim('energy_row__energy_type')} = {_quote(energy_type)}"]
    if sub_sector:
        wheres.append(f"{_dim('energy_row__sub_sector')} = {_quote(sub_sector)}")
    if place_where:
        wheres.append(place_where)
    year_of = lambda row: int(row["metric_time__year"][:4])

    rows = _mf_query([metric, "figures_reported", "figures_expected", "coverage_utility"],
                     ["metric_time__year", "energy_row__energy_unit"], wheres, years)
    results = []
    for row in sorted(rows, key=year_of):
        if year_of(row) in years:
            value = _num(row.get(metric))
            unit = "tCO2e" if metric == "emissions_utility" else row.get("energy_row__energy_unit")
            if metric == "consumption_per_connection":
                unit = f"{unit} per connection"
            shown, shown_unit = _display(metric, value, unit)
            results.append({
                "year": year_of(row),
                "value": value,
                "unit": unit,
                "value_display": shown,
                "display_unit": shown_unit,
                "figures_reported": _num(row.get("figures_reported")),
                "figures_expected": _num(row.get("figures_expected")),
                "coverage": _num(row.get("coverage_utility")),
            })

    gap_where = (f"({_dim('energy_row__value_status')} in ('withheld', 'not_reported', 'suspect') "
                 f"or ({_dim('energy_row__value_status')} = 'reported' and {_dim('energy_row__flag_reason')} is not null))")
    gap_rows = _mf_query(["figures_expected"],
                         ["metric_time__year", "energy_row__source_name", "energy_row__sub_sector",
                          "energy_row__value_status", "energy_row__flag_reason_plain"],
                         wheres + [gap_where], years)
    notes = [{
        "year": year_of(r),
        "source": r.get("energy_row__source_name"),
        "sub_sector": r.get("energy_row__sub_sector"),
        "status": "caveat" if r.get("energy_row__value_status") == "reported" else r.get("energy_row__value_status"),
        "reason": r.get("energy_row__flag_reason_plain") or None,  # plain words; the seed keeps the analyst note
        "figures": _num(r.get("figures_expected")),
    } for r in sorted(gap_rows, key=year_of) if year_of(r) in years]

    found = {r["year"] for r in results}
    missing = sorted(set(years) - found)
    no_figures = [y for y in missing if y not in YEARS_WITHOUT_DATA]
    return {
        "looked_up": {"metric": metric, "place_type": place_type, "place": canonical,
                      "energy_type": energy_type, "sub_sector": sub_sector or "all", "years": years},
        "results": results,
        "years_without_data": [y for y in missing if y in YEARS_WITHOUT_DATA],  # years CEEI doesn't cover
        "no_figures": ({"years": no_figures,
                        "note": "No figures for this place, energy type and year(s). "
                                "The fuel may not be supplied here; this isn't a gap in CEEI's years."}
                       if no_figures else None),
        "gaps_and_caveats": notes,
        "citation": {"source": SOURCE_LABEL, "metric": METRIC_LABELS[metric], "years": sorted(found)},
        "citation_exact": {"metric": metric, "source_file": SOURCE_FILE},
    }


def run_compare_years(args):
    if not isinstance(args, dict):
        raise ToolError("Arguments must be a JSON object.")
    metric = args.get("metric")
    if metric not in ("consumption_utility", "emissions_utility"):
        raise ToolError("compare_years supports consumption_utility and emissions_utility only.")
    start, end = args.get("start_year"), args.get("end_year")
    if not isinstance(start, int) or not isinstance(end, int) or start >= end:
        raise ToolError("start_year and end_year must be whole years, with start_year before end_year.")
    for year in (start, end):
        if year in YEARS_WITHOUT_DATA:
            # Worded for users: the model sometimes repeats it as its whole answer.
            raise ToolError(f"CEEI has no data for {year}. It has data for {YEARS_WITH_DATA_TEXT}. "
                            f"Which of those years would you like to use instead?")
    lookup = {k: args.get(k) for k in ("metric", "place_type", "place_name", "energy_type", "sub_sector")}
    lookup["years"] = [start, end]
    base = run_get_metric({k: v for k, v in lookup.items() if v is not None})
    by_year = {r["year"]: r for r in base["results"]}
    if start not in by_year or end not in by_year:
        missing = [y for y in (start, end) if y not in by_year]
        raise ToolError(f"No figures for {missing} for this place and energy type, so there's no change to report.")
    first, last = by_year[start], by_year[end]
    change = None if first["value"] is None or last["value"] is None else last["value"] - first["value"]
    percent = (round(change / first["value"] * 100, 1)
               if change is not None and first["value"] else None)
    shown, shown_unit = _display(metric, change, first["unit"])
    full_coverage = first["coverage"] == 1 and last["coverage"] == 1
    return {
        "looked_up": {**base["looked_up"], "start_year": start, "end_year": end},
        "start": first,
        "end": last,
        "change": {"value": change, "unit": first["unit"], "value_display": shown,
                   "display_unit": shown_unit, "percent": percent},
        "comparable": full_coverage,
        "comparability_note": None if full_coverage else
            "Coverage is below 1 in at least one year, so part of the change may come from missing figures.",
        "gaps_and_caveats": base["gaps_and_caveats"],
        "citation": base["citation"],
        "citation_exact": base["citation_exact"],
    }


def run_tool(name, arguments_json):
    """Runs one tool call and returns a JSON-safe dict; problems come back as {"error": ...}."""
    try:
        args = json.loads(arguments_json) if isinstance(arguments_json, str) else arguments_json
    except json.JSONDecodeError:
        return {"error": "Arguments weren't valid JSON."}
    try:
        if name == "get_metric":
            return run_get_metric(args)
        if name == "compare_years":
            return run_compare_years(args)
        return {"error": f"Unknown tool {name!r}."}
    except ToolError as exc:
        return {"error": str(exc)}

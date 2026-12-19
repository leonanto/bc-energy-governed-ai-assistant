from pathlib import Path

import duckdb
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx"
)
DATABASE_PATH = PROJECT_ROOT / "data" / "profile.duckdb"


def main() -> None:
    df = pd.read_excel(
        SOURCE_PATH,
        sheet_name="Combined",
        dtype=str,
        keep_default_na=False,
    )
    df["source_row"] = df.index + 2

    con = duckdb.connect(str(DATABASE_PATH))
    try:
        con.execute("CREATE OR REPLACE TABLE combined AS SELECT * FROM df")
        row_count = con.execute("SELECT COUNT(*) FROM combined").fetchone()[0]
    finally:
        con.close()

    print(f"Loaded {row_count:,} rows into {DATABASE_PATH.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    main()

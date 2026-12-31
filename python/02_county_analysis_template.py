"""County-level analysis template; adapt verified field names after inspection."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CLEAN = ROOT / "data" / "cleaned"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

FACILITY_FILE = CLEAN / "facilities_cleaned.csv"
POPULATION_FILE = CLEAN / "population_cleaned.csv"
COUNTY_COLUMN = "county"
POPULATION_COLUMN = "population"

def main():
    if not FACILITY_FILE.exists() or not POPULATION_FILE.exists():
        print("Required cleaned CSV files are not present yet.")
        print("Inspect and clean the official source files first.")
        return

    facilities = pd.read_csv(FACILITY_FILE)
    population = pd.read_csv(POPULATION_FILE)
    print("Facility columns:", list(facilities.columns))
    print("Population columns:", list(population.columns))

    if COUNTY_COLUMN not in facilities.columns or COUNTY_COLUMN not in population.columns:
        print("County field not found. Update COUNTY_COLUMN to the verified field name.")
        return
    if POPULATION_COLUMN not in population.columns:
        print("Population field not found. Update POPULATION_COLUMN.")
        return

    facilities[COUNTY_COLUMN] = facilities[COUNTY_COLUMN].astype("string").str.strip()
    population[COUNTY_COLUMN] = population[COUNTY_COLUMN].astype("string").str.strip()
    counts = (facilities.dropna(subset=[COUNTY_COLUMN])
              .groupby(COUNTY_COLUMN).size()
              .reset_index(name="registered_facilities"))
    result = population.merge(counts, on=COUNTY_COLUMN, how="left")
    result["registered_facilities"] = result["registered_facilities"].fillna(0)
    result["people_per_registered_facility"] = (
        result[POPULATION_COLUMN] /
        result["registered_facilities"].replace(0, pd.NA)
    )
    output = REPORTS / "county_facility_population_summary.csv"
    result.to_csv(output, index=False)
    print(f"Saved: {output}")

if __name__ == "__main__":
    main()

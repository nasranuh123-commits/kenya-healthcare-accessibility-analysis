"""Inspect source workbooks and CSVs placed in data/raw/.

Run from the project root:
    python3 python/01_inspect_and_clean.py

This first pass reports workbook sheets/columns and makes conservative cleaned
copies of CSV files. It does not guess unknown field names.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
CLEAN = ROOT / "data" / "cleaned"
CLEAN.mkdir(parents=True, exist_ok=True)

def main():
    source_files = [p for p in RAW.iterdir() if p.is_file() and not p.name.startswith(".")]
    if not source_files:
        print("No source files found. Put the KNBS workbook in data/raw first.")
        return

    for path in source_files:
        if path.suffix.lower() in [".xlsx", ".xls"]:
            print(f"\nWORKBOOK: {path.name}")
            book = pd.ExcelFile(path)
            for sheet in book.sheet_names:
                preview = pd.read_excel(path, sheet_name=sheet, nrows=5)
                print(f"  SHEET: {sheet}")
                print("  COLUMNS:", list(preview.columns))
                print(preview.head(3).to_string(index=False))
        elif path.suffix.lower() == ".csv":
            print(f"\nCSV: {path.name}")
            frame = pd.read_csv(path)
            print("COLUMNS:", list(frame.columns))
            frame.columns = [
                str(c).strip().lower().replace(" ", "_").replace("-", "_")
                for c in frame.columns
            ]
            for col in frame.select_dtypes(include="object").columns:
                frame[col] = frame[col].astype("string").str.strip()
            output = CLEAN / f"{path.stem}_cleaned.csv"
            frame.to_csv(output, index=False)
            print(f"Saved conservative cleaned copy: {output}")
        else:
            print(f"Skipped unsupported file: {path.name}")

    print("\nInspection complete. Review columns before proceeding.")

if __name__ == "__main__":
    main()

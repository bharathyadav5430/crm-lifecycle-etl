
import pandas as pd
import logging
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Input folder
RAW_DATA_DIR = BASE_DIR / "data" / "raw"

# Output folder
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

# Configure logging
logging.basicConfig(
    filename=OUTPUT_DIR / "extract.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def extract_data():

    files = [
        "leads.csv",
        "activities.csv",
        "opportunities.csv",
        "orders.csv",
        "tickets.csv"
    ]

    extracted_data = {}

    for file in files:

        file_path = RAW_DATA_DIR / file

        if not file_path.exists():
            print("File not found:", file)
            continue

        df = pd.read_csv(file_path)

        extracted_data[file.replace(".csv", "")] = df

        print("\nFILE:", file)
        print("ROWS:", len(df))
        print("COLUMNS:", df.columns.tolist())

        logging.info(
            "%s extracted successfully. Rows: %s",
            file,
            len(df)
        )

    print("\nTotal files extracted:", len(extracted_data))

    return extracted_data


if __name__ == "__main__":
    data = extract_data()

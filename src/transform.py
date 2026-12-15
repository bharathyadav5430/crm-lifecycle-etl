
import pandas as pd
import logging
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=OUTPUT_DIR / "transform.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def transform_data(data):

    transformed_data = {}
    quarantined_data = {}

    for name, df in data.items():

        print("\nProcessing:", name)

        df = df.copy()

        # Clean column names
        df.columns = df.columns.str.strip()

        # Clean text values
        for column in df.select_dtypes(include=["object", "str"]).columns:
            df[column] = df[column].str.strip()

        # Identify duplicates
        duplicate_rows = df[df.duplicated(keep="first")].copy()
        clean_df = df.drop_duplicates(keep="first").copy()

        # Validate required fields
        if name == "leads":

            required_columns = [
                "lead_id",
                "created_date",
                "lead_status"
            ]

            invalid_mask = clean_df[required_columns].isnull().any(axis=1)

        else:

            invalid_mask = clean_df.isnull().any(axis=1)

        missing_rows = clean_df[invalid_mask].copy()
        valid_df = clean_df[~invalid_mask].copy()

        # Combine quarantined records
        quarantine_df = pd.concat(
            [duplicate_rows, missing_rows]
        ).drop_duplicates()

        transformed_data[name] = valid_df
        quarantined_data[name] = quarantine_df

        print("Original rows:", len(data[name]))
        print("Duplicate rows:", len(duplicate_rows))
        print("Missing required rows:", len(missing_rows))
        print("Valid rows:", len(valid_df))

        logging.info(
            "%s: original=%s duplicates=%s invalid=%s valid=%s",
            name,
            len(data[name]),
            len(duplicate_rows),
            len(missing_rows),
            len(valid_df)
        )

    return transformed_data, quarantined_data

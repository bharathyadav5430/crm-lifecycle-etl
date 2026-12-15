
import sqlite3
import pandas as pd
from pathlib import Path


def load_database(data):

    base_dir = Path(__file__).resolve().parent.parent
    database_path = base_dir / "output" / "crm_warehouse.db"

    connection = sqlite3.connect(database_path)

    date_columns = {
        "leads": ["created_date"],
        "activities": ["activity_date"],
        "opportunities": ["close_date"],
        "orders": ["order_date", "contract_end_date"],
        "tickets": ["opened_date"]
    }

    for table_name, dataframe in data.items():

        df = dataframe.copy()

        # Normalize monetary amounts
        if "amount" in df.columns:
            df["amount"] = pd.to_numeric(
                df["amount"].astype(str)
                .str.replace(r"[$,]", "", regex=True)
                .str.strip(),
                errors="coerce"
            )

        # Normalize dates to YYYY-MM-DD
        for column in date_columns.get(table_name, []):

            df[column] = pd.to_datetime(
                df[column],
                format="mixed",
                errors="coerce"
            ).dt.strftime("%Y-%m-%d")

        df.to_sql(
            table_name,
            connection,
            if_exists="replace",
            index=False
        )

        print(
            table_name,
            "loaded successfully:",
            len(df),
            "rows"
        )

    connection.close()

    print("\nDATABASE LOADING COMPLETED!")

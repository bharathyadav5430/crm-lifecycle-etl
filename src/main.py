from database import load_database
from extract import extract_data
from transform import transform_data
from scoring import calculate_lead_scores
from lifecycle import classify_leads
from pathlib import Path
import pandas as pd


def main():

    print("========== CRM ETL PIPELINE ==========")

    # STEP 1: Extract
    print("\nSTEP 1: EXTRACTING DATA")

    extracted_data = extract_data()

    # STEP 2: Transform
    print("\nSTEP 2: TRANSFORMING DATA")

    transformed_data, quarantined_data = transform_data(
        extracted_data
    )

    # STEP 3: Calculate lead scores
    print("\nSTEP 3: CALCULATING LEAD SCORES")

    leads = transformed_data["leads"]
    activities = transformed_data["activities"]

    lead_scores = calculate_lead_scores(activities)

    leads = leads.merge(
        lead_scores,
        on="lead_id",
        how="left"
    )

    leads["lead_score"] = leads["lead_score"].fillna(0)

    transformed_data["leads"] = leads

    print("Total leads scored:", len(leads))

    print("\nTop 10 leads:")
    print(
        leads[["lead_id", "lead_score"]]
        .sort_values("lead_score", ascending=False)
        .head(10)
    )

    # STEP 4: Quarantine orphan child records
    print("\nSTEP 4: CHECKING CHILD RECORD RELATIONSHIPS")

    valid_lead_ids = set(transformed_data["leads"]["lead_id"])

    for table in ["activities", "opportunities", "orders", "tickets"]:

        child_df = transformed_data[table].copy()

        orphan_mask = ~child_df["lead_id"].isin(valid_lead_ids)

        orphan_rows = child_df[orphan_mask].copy()
        orphan_rows["reason"] = "UNKNOWN_LEAD_ID"

        quarantined_data[table] = pd.concat(
            [quarantined_data[table], orphan_rows],
            ignore_index=True
        )

        transformed_data[table] = child_df[~orphan_mask].copy()

        print(table, "orphan records:", len(orphan_rows))

    # STEP 5: Lifecycle routing
    print("\nSTEP 5: LIFECYCLE ROUTING")

    routing = classify_leads(
        transformed_data["leads"],
        transformed_data["opportunities"],
        transformed_data["orders"],
        transformed_data["tickets"]
    )

    transformed_data["leads"] = transformed_data["leads"].merge(
        routing,
        on="lead_id",
        how="left"
    )

    print("\nLIFECYCLE SUMMARY:")
    print(transformed_data["leads"]["lifecycle_stage"].value_counts())

    print("\nTEAM WORKLOAD:")
    print(transformed_data["leads"]["team"].value_counts())

    # STEP 6: Save clean, quarantine and team queue files
    print("\nSTEP 6: SAVING OUTPUT FILES")

    base_dir = Path(__file__).resolve().parent.parent
    output_dir = base_dir / "output"
    output_dir.mkdir(exist_ok=True)

    for name, df in transformed_data.items():

        output_file = output_dir / f"{name}_clean.csv"
        df.to_csv(output_file, index=False)

        print("Saved:", output_file.name)

    for name, df in quarantined_data.items():

        output_file = output_dir / f"{name}_quarantine.csv"
        df.to_csv(output_file, index=False)

        print("Saved:", output_file.name)

    # Create one queue per team
    for team, queue in transformed_data["leads"].groupby("team"):

        filename = (
            team.lower()
            .replace(" ", "_")
            .replace("(", "")
            .replace(")", "")
        )

        queue.to_csv(
            output_dir / f"{filename}_queue.csv",
            index=False
        )

        print("Saved queue:", filename + "_queue.csv")
            # STEP 7: Load database
    print("\nSTEP 7: LOADING DATABASE")

    load_database(transformed_data)

    # Final summary
    print("\n========== PIPELINE SUMMARY ==========")

    for name, df in transformed_data.items():
        print(
            name,
            "| Valid rows:", len(df),
            "| Quarantined rows:", len(quarantined_data[name])
        )

    print("\nETL PIPELINE COMPLETED!")


if __name__ == "__main__":
    main()

import pandas as pd

ACTIVITY_WEIGHTS = {
    "web_visit": 1,
    "email_open": 2,
    "form_submit": 5,
    "call": 8,
    "meeting": 12,
    "demo_request": 15
}


def calculate_lead_scores(activities):

    df = activities.copy()

    # Assign points based on activity type
    df["points"] = (
        df["activity_type"]
        .map(ACTIVITY_WEIGHTS)
        .fillna(0)
    )

    # Calculate total score for each lead
    scores = (
        df.groupby("lead_id")["points"]
        .sum()
        .reset_index()
    )

    scores.rename(
        columns={"points": "lead_score"},
        inplace=True
    )

    return scores

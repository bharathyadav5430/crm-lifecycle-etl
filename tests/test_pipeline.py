
import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "src")
)

from transform import transform_data
from lifecycle import classify_leads


class TestDataCleaning(unittest.TestCase):

    def test_missing_required_lead_is_quarantined(self):

        leads = pd.DataFrame([
            {
                "lead_id": "L001",
                "created_date": "2026-11-01",
                "lead_status": "QUALIFIED"
            },
            {
                "lead_id": "L002",
                "created_date": None,
                "lead_status": "WORKING"
            }
        ])

        clean, quarantine = transform_data({"leads": leads})

        self.assertEqual(len(clean["leads"]), 1)
        self.assertEqual(len(quarantine["leads"]), 1)

    def test_duplicate_lead_is_removed(self):

        leads = pd.DataFrame([
            {
                "lead_id": "L001",
                "created_date": "2026-11-01",
                "lead_status": "QUALIFIED"
            },
            {
                "lead_id": "L001",
                "created_date": "2026-11-01",
                "lead_status": "QUALIFIED"
            }
        ])

        clean, quarantine = transform_data({"leads": leads})

        self.assertEqual(len(clean["leads"]), 1)
        self.assertEqual(len(quarantine["leads"]), 1)


class TestLifecycleRouting(unittest.TestCase):

    def test_high_severity_ticket_routes_to_service(self):

        leads = pd.DataFrame([
            {
                "lead_id": "L001",
                "lead_status": "WORKING"
            }
        ])

        opportunities = pd.DataFrame(
            columns=["lead_id", "stage"]
        )

        orders = pd.DataFrame(
            columns=["lead_id", "order_date", "contract_end_date"]
        )

        tickets = pd.DataFrame([
            {
                "lead_id": "L001",
                "status": "Open",
                "severity": "High"
            }
        ])

        result = classify_leads(
            leads, opportunities, orders, tickets
        )

        self.assertEqual(result.iloc[0]["team"], "Service")
        self.assertEqual(result.iloc[0]["priority"], "High")

    def test_upcoming_contract_routes_to_renewals(self):

        leads = pd.DataFrame([
            {
                "lead_id": "L002",
                "lead_status": "WORKING"
            }
        ])

        opportunities = pd.DataFrame(
            columns=["lead_id", "stage"]
        )

        orders = pd.DataFrame([
            {
                "lead_id": "L002",
                "order_date": "2026-05-01",
                "contract_end_date": "2026-12-15"
            }
        ])

        tickets = pd.DataFrame(
            columns=["lead_id", "status", "severity"]
        )

        result = classify_leads(
            leads, opportunities, orders, tickets
        )

        self.assertEqual(result.iloc[0]["team"], "Renewals")
        self.assertEqual(result.iloc[0]["priority"], "High")


if __name__ == "__main__":
    unittest.main()

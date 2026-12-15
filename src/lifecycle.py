
import pandas as pd

TODAY = pd.Timestamp("2026-11-16")


def classify_leads(leads, opportunities, orders, tickets):

    results = []

    # Prepare dates
    orders = orders.copy()
    orders["order_date"] = pd.to_datetime(
        orders["order_date"], format="mixed", errors="coerce"
    )
    orders["contract_end_date"] = pd.to_datetime(
        orders["contract_end_date"], format="mixed", errors="coerce"
    )

    for _, lead in leads.iterrows():

        lead_id = lead["lead_id"]

        lead_opps = opportunities[
            opportunities["lead_id"] == lead_id
        ]

        lead_orders = orders[
            orders["lead_id"] == lead_id
        ]

        lead_tickets = tickets[
            tickets["lead_id"] == lead_id
        ]

        stage = "MQL"
        team = "Marketing Nurture"
        priority = "Low"
        reason = "No active sales or customer signals"

        # Rule 1: High severity open or escalated ticket
        active_tickets = lead_tickets[
            lead_tickets["status"].astype(str).str.lower().isin(
                ["open", "escalated"]
            )
        ]

        high_tickets = active_tickets[
            active_tickets["severity"].astype(str).str.lower() == "high"
        ]

        if not high_tickets.empty:

            stage = "Support Required"
            team = "Service"
            priority = "High"
            reason = "Customer has an open high-severity ticket"

        # Rule 2: Renewal within 90 days
        elif not lead_orders.empty:

            upcoming = lead_orders[
                lead_orders["contract_end_date"].between(
                    TODAY, TODAY + pd.Timedelta(days=90)
                )
            ]

            if not upcoming.empty:

                stage = "Renewal Due"
                team = "Renewals"
                priority = "High"
                reason = "Contract expires within 90 days"

            # Rule 3: Recent customer order
            elif lead_orders["order_date"].max() >= (
                TODAY - pd.Timedelta(days=30)
            ):

                stage = "Onboarding"
                team = "Customer Success (Onboarding)"
                priority = "High"
                reason = "Customer placed a recent order"

            # Rule 4: Existing customer
            else:

                stage = "Existing Customer"
                team = "Account Management"
                priority = "Medium"
                reason = "Customer has an existing order"

        # Rule 5: Active opportunity
        elif not lead_opps.empty:

            active_opps = lead_opps[
                ~lead_opps["stage"].astype(str).str.lower().isin(
                    ["closed won", "closed lost"]
                )
            ]

            if not active_opps.empty:

                stage = "Opportunity"
                team = "Enterprise Sales"
                priority = "High"
                reason = "Lead has an active sales opportunity"

            else:
                stage = "Lost"
                team = "Win-back"
                priority = "Medium"
                reason = "All recorded opportunities are closed"

        # Rule 6 and 7: Lead status
        elif str(lead["lead_status"]).strip().upper() == "QUALIFIED":

            stage = "SQL"
            team = "Inside Sales"
            priority = "High"
            reason = "Lead status is qualified"

        elif str(lead["lead_status"]).strip().upper() == "LOST":

            stage = "Lost"
            team = "Win-back"
            priority = "Medium"
            reason = "Lead status is lost"

        results.append({
            "lead_id": lead_id,
            "lifecycle_stage": stage,
            "team": team,
            "priority": priority,
            "routing_reason": reason
        })

    return pd.DataFrame(results)

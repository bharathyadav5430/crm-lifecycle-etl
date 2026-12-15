# CRM Lifecycle Design

## 1. Objective
The objective is to classify CRM leads into lifecycle stages
and route them to the appropriate business teams.

## 2. Lifecycle Routing Rules

| Priority | Condition | Lifecycle Stage | Assigned Team |
|---|---|---|---|
| 1 | Open or Escalated High Severity Ticket | Support Required | Service |
| 2 | Contract ending within 90 days | Renewal Due | Renewals |
| 3 | Recent order within 30 days | Onboarding | Customer Success |
| 4 | Existing order | Existing Customer | Account Management |
| 5 | Active opportunity | Opportunity | Enterprise Sales |
| 6 | Qualified lead | SQL | Inside Sales |
| 7 | Lost lead | Lost | Win-back |
| 8 | Remaining leads | MQL | Marketing Nurture |

## 3. Business Assumptions

- Reference date: 2026-11-16.
- Renewal window: Next 90 days.
- Recent order window: Previous 30 days.
- High-severity support issues receive the highest routing priority.
- A lead is assigned to one primary lifecycle team.

## 4. Renewal Analysis

- Renewal candidates identified: 11.
- Routed to Renewals: 8.
- Routed to Service: 3.
- Service takes priority when a lead has a high-severity support issue.

## 5. Design Decision

The pipeline applies routing rules in priority order.
This prevents a lead requiring urgent support from being
routed only to the renewal team.
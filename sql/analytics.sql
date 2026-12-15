
-- =========================================
-- FURNISHKA CRM LIFECYCLE ETL ANALYTICS
-- Reference date: 2026-11-16
-- =========================================


-- 1. Number of leads per lifecycle stage

SELECT
    lifecycle_stage,
    COUNT(*) AS total_leads
FROM leads
GROUP BY lifecycle_stage
ORDER BY total_leads DESC;


-- 2. Team workload by priority

SELECT
    team,
    priority,
    COUNT(*) AS total_leads
FROM leads
GROUP BY team, priority
ORDER BY team, priority;


-- 3. Customer value in the next 90-day renewal window

SELECT
    l.lead_id,
    l.company,
    SUM(o.amount) AS renewal_contract_value,
    MIN(o.contract_end_date) AS next_contract_end_date
FROM leads l
JOIN orders o
    ON l.lead_id = o.lead_id
WHERE o.contract_end_date BETWEEN
    '2026-11-16' AND '2027-02-14'
GROUP BY l.lead_id, l.company
ORDER BY renewal_contract_value DESC;


-- 4. Lead source with the best SQL-or-better conversion share

SELECT
    source,
    COUNT(*) AS total_leads,
    SUM(
        CASE
            WHEN lifecycle_stage IN (
                'SQL',
                'Opportunity',
                'Onboarding',
                'Existing Customer',
                'Renewal Due',
                'Support Required'
            )
            THEN 1
            ELSE 0
        END
    ) AS sql_or_better_leads,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN lifecycle_stage IN (
                    'SQL',
                    'Opportunity',
                    'Onboarding',
                    'Existing Customer',
                    'Renewal Due',
                    'Support Required'
                )
                THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS conversion_percentage

FROM leads
GROUP BY source
ORDER BY conversion_percentage DESC;


-- 5. Customers with high-severity open tickets,
-- ranked by total order value

WITH customer_values AS (
    SELECT
        lead_id,
        SUM(amount) AS total_order_value
    FROM orders
    GROUP BY lead_id
)

SELECT
    l.lead_id,
    l.company,
    t.ticket_id,
    t.status,
    t.severity,
    COALESCE(cv.total_order_value, 0) AS total_order_value

FROM tickets t

JOIN leads l
    ON t.lead_id = l.lead_id

LEFT JOIN customer_values cv
    ON l.lead_id = cv.lead_id

WHERE LOWER(TRIM(t.status)) = 'open'
  AND LOWER(TRIM(t.severity)) = 'high'

ORDER BY total_order_value DESC;


-- TASK 3: POINTS EXPIRY ALERTS

USE loyalty_db;

-- Find members whose points expire
-- between 16 December 2026 and 31 January 2027.

SELECT

    m.member_id,

    m.name,

    p.purchase_id,

    p.purchase_date,

    FLOOR(p.amount / 100) AS points,

    DATE_ADD(
        p.purchase_date,
        INTERVAL 365 DAY
    ) AS expiry_date

FROM members m


-- Connect members and purchases

JOIN purchases p

ON m.member_id = p.member_id


-- Filter expiry dates

WHERE DATE_ADD(
    p.purchase_date,
    INTERVAL 365 DAY
)
BETWEEN '2026-12-16' AND '2027-01-31'


-- Display earliest expiry first

ORDER BY expiry_date;



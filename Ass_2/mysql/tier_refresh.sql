
-- TASK 4: MEMBER TIER REFRESH

USE loyalty_db;


-- STEP 1: Display tiers BEFORE update

SELECT
    member_id,
    name,
    tier AS old_tier

FROM members

ORDER BY member_id;


-- STEP 2: Start transaction

START TRANSACTION;


-- STEP 3: Calculate spending and update tiers

UPDATE members m

LEFT JOIN
(

    -- Calculate total spending of each member
    -- during the previous 12 months.

    SELECT

        member_id,

        SUM(amount) AS total_spend

    FROM purchases

    WHERE purchase_date BETWEEN
        '2025-12-16' AND '2026-12-16'

    GROUP BY member_id

) AS spending

ON m.member_id = spending.member_id


-- Assign tier based on total spending

SET m.tier =

CASE

    WHEN COALESCE(spending.total_spend, 0) >= 50000
    THEN 'GOLD'

    WHEN COALESCE(spending.total_spend, 0) >= 20000
    THEN 'SILVER'

    ELSE 'BASIC'

END;


-- STEP 4: Display spending and updated tiers

SELECT

    m.member_id,

    m.name,

    COALESCE(spending.total_spend, 0) AS total_spend,

    m.tier AS new_tier

FROM members m

LEFT JOIN
(

    SELECT

        member_id,

        SUM(amount) AS total_spend

    FROM purchases

    WHERE purchase_date BETWEEN
        '2025-12-16' AND '2026-12-16'

    GROUP BY member_id

) AS spending

ON m.member_id = spending.member_id

ORDER BY m.member_id;


-- STEP 5: Commit transaction

COMMIT;


-- STEP 6: Verify final saved tiers

SELECT
    member_id,
    name,
    tier AS final_tier

FROM members

ORDER BY member_id;



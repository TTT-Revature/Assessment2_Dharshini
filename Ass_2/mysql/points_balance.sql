
-- TASK 2: POINTS AND RUNNING BALANCE

USE loyalty_db;

-- PART A: Calculate points earned and expiry date

SELECT
    purchase_id,
    member_id,
    purchase_date,
    amount,

    FLOOR(amount / 100) AS points_earned,

    DATE_ADD(
        purchase_date,
        INTERVAL 365 DAY
    ) AS expiry_date

FROM purchases

ORDER BY member_id, purchase_date;


--Calculate running points balance


SELECT
    member_id,
    transaction_date,
    transaction_type,
    points_change,

    -- Calculate running balance for each member

    SUM(points_change) OVER (
        PARTITION BY member_id
        ORDER BY
            transaction_date,
            transaction_order,
            transaction_id

        ROWS BETWEEN UNBOUNDED PRECEDING
        AND CURRENT ROW

    ) AS running_balance

FROM
(

    -- Purchase transactions

    SELECT
        member_id,
        purchase_date AS transaction_date,
        purchase_id AS transaction_id,

        'PURCHASE' AS transaction_type,

        FLOOR(amount / 100) AS points_change,

        1 AS transaction_order

    FROM purchases


    UNION ALL


    -- Redemption transactions

    SELECT
        member_id,
        redeemed_on AS transaction_date,
        redemption_id AS transaction_id,

        'REDEMPTION' AS transaction_type,

        -points AS points_change,

        2 AS transaction_order

    FROM redemptions

) AS transactions

ORDER BY
    member_id,
    transaction_date,
    transaction_order;


-- PART C: Final cumulative balance of each member

SELECT
    member_id,
    SUM(points_change) AS total_points_balance

FROM
(

    SELECT
        member_id,
        FLOOR(amount / 100) AS points_change

    FROM purchases


    UNION ALL


    SELECT
        member_id,
        -points AS points_change

    FROM redemptions

) AS all_transactions

GROUP BY member_id

ORDER BY member_id;



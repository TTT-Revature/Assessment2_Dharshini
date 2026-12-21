
-- TASK 5: STORE-WISE MONTHLY REPORT

USE loyalty_db;


-- Calculate monthly revenue for each store and revenue contributed by GOLD members.

SELECT

    -- Store name

    p.store,


    -- Convert purchase date into year-month format

    DATE_FORMAT(
        p.purchase_date,
        '%Y-%m'
    ) AS purchase_month,


    -- Calculate total revenue

    SUM(p.amount) AS total_revenue,


    -- Count unique members

    COUNT(DISTINCT p.member_id) AS distinct_members,


    -- Calculate revenue from GOLD members

    SUM(

        CASE

            WHEN m.tier = 'GOLD'
            THEN p.amount

            ELSE 0

        END

    ) AS gold_revenue,


    -- Calculate GOLD revenue percentage

    ROUND(

        SUM(

            CASE

                WHEN m.tier = 'GOLD'
                THEN p.amount

                ELSE 0

            END

        ) * 100.0 / SUM(p.amount),

        2

    ) AS gold_revenue_percentage


-- Connect purchases and members

FROM purchases p

JOIN members m

ON p.member_id = m.member_id


-- Group results by store and month

GROUP BY

    p.store,

    DATE_FORMAT(
        p.purchase_date,
        '%Y-%m'
    )


-- Sort the report

ORDER BY

    p.store,

    purchase_month;



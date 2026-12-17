
DROP DATABASE IF EXISTS supermarket_loyalty_db;

CREATE DATABASE supermarket_loyalty_db;

USE supermarket_loyalty_db;


CREATE TABLE members (
    member_id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    joined_on DATE NOT NULL,
    tier ENUM('BASIC', 'SILVER', 'GOLD')
         NOT NULL DEFAULT 'BASIC'
);


CREATE TABLE purchases (
    purchase_id INT PRIMARY KEY,
    member_id INT NOT NULL,
    store VARCHAR(100) NOT NULL,
    purchase_date DATE NOT NULL,
    amount DECIMAL(12,2) NOT NULL,

    CONSTRAINT fk_purchase_member
        FOREIGN KEY (member_id)
        REFERENCES members(member_id),

    CONSTRAINT chk_purchase_amount
        CHECK (amount > 0),

    INDEX idx_member_purchase_date
        (member_id, purchase_date)
);


CREATE TABLE redemptions (
    redemption_id INT PRIMARY KEY,
    member_id INT NOT NULL,
    redeemed_on DATE NOT NULL,
    points INT NOT NULL,

    CONSTRAINT fk_redemption_member
        FOREIGN KEY (member_id)
        REFERENCES members(member_id),

    CONSTRAINT chk_redemption_points
        CHECK (points > 0)
);


INSERT INTO members
(member_id, name, joined_on, tier)
VALUES
(1, 'Anitha', '2024-03-10', 'BASIC'),
(2, 'Bhaskar', '2025-01-22', 'BASIC'),
(3, 'Charles', '2025-08-05', 'BASIC'),
(4, 'Durga', '2026-06-01', 'BASIC');



INSERT INTO purchases
(purchase_id, member_id, store, purchase_date, amount)
VALUES
(1, 1, 'Anna Nagar', '2025-11-20', 18450),
(2, 1, 'Anna Nagar', '2026-02-14', 12600),
(3, 1, 'Velachery', '2026-07-30', 24990),
(4, 2, 'Velachery', '2025-12-28', 3400),
(5, 2, 'Velachery', '2026-09-18', 8760),
(6, 3, 'Anna Nagar', '2026-10-02', 56300),
(7, 3, 'Anna Nagar', '2026-11-28', 4150),
(8, 1, 'Anna Nagar', '2026-12-10', 2399),
(9, 2, 'T Nagar', '2026-12-12', 1250);



INSERT INTO redemptions
(redemption_id, member_id, redeemed_on, points)
VALUES
(1, 1, '2026-08-15', 300),
(2, 3, '2026-11-30', 400);



SELECT * FROM members;

SELECT * FROM purchases;

SELECT * FROM redemptions;


SELECT purchase_id, member_id, store, purchase_date, amount,
FLOOR(amount / 100) AS points_earned,
DATE_ADD(
        purchase_date,
        INTERVAL 365 DAY
    ) AS expiry_date

FROM purchases
ORDER BY member_id, purchase_date;

WITH all_transactions AS (

    SELECT p.member_id, m.name AS member_name, p.purchase_date AS transaction_date,'PURCHASE' AS transaction_type, p.purchase_id AS transaction_id,

        FLOOR(p.amount / 100) AS points_change,

        DATE_ADD(
            p.purchase_date,
            INTERVAL 365 DAY
        ) AS expiry_date

    FROM purchases p

    JOIN members m
        ON p.member_id = m.member_id


    UNION ALL


    SELECT
        r.member_id,
        m.name AS member_name,
        r.redeemed_on AS transaction_date,

        'REDEMPTION' AS transaction_type,

        r.redemption_id AS transaction_id,

        -r.points AS points_change,

        NULL AS expiry_date

    FROM redemptions r

    JOIN members m
        ON r.member_id = m.member_id
)


SELECT
    member_id,
    member_name,
    transaction_date,
    transaction_type,
    transaction_id,
    points_change,
    expiry_date,

    SUM(points_change) OVER (
        PARTITION BY member_id

        ORDER BY
            transaction_date,
            transaction_type,
            transaction_id

        ROWS BETWEEN UNBOUNDED PRECEDING
                 AND CURRENT ROW
    ) AS running_points_balance

FROM all_transactions

ORDER BY
    member_id,
    transaction_date,
    transaction_type,
    transaction_id;


SHOW INDEX FROM purchases;


DESCRIBE members;

DESCRIBE purchases;

DESCRIBE redemptions;

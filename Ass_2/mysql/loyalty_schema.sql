

-- TASK 1: DATABASE, TABLES AND SAMPLE DATA


CREATE DATABASE IF NOT EXISTS loyalty_db;

USE loyalty_db;


-- Step 2: Create members table

CREATE TABLE members (
    member_id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    joined_on DATE NOT NULL,

    tier ENUM('BASIC', 'SILVER', 'GOLD')
    DEFAULT 'BASIC'
);


-- Step 3: Create purchases table

CREATE TABLE purchases (
    purchase_id INT PRIMARY KEY,
    member_id INT NOT NULL,
    store VARCHAR(100) NOT NULL,
    purchase_date DATE NOT NULL,
    amount DECIMAL(10,2) NOT NULL,

    CONSTRAINT fk_purchase_member
    FOREIGN KEY (member_id)
    REFERENCES members(member_id),

    CONSTRAINT chk_purchase_amount
    CHECK (amount > 0)
);


-- Step 4: Create index

CREATE INDEX idx_member_purchase_date
ON purchases(member_id, purchase_date);


-- Step 5: Create redemptions table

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


-- Step 6: Insert members

INSERT INTO members
(member_id, name, joined_on, tier)
VALUES
(1, 'Anitha', '2024-03-10', 'BASIC'),
(2, 'Bhaskar', '2025-01-22', 'BASIC'),
(3, 'Charles', '2025-08-05', 'BASIC'),
(4, 'Durga', '2026-06-01', 'BASIC');


-- Step 7: Insert purchases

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


-- Step 8: Insert redemptions

INSERT INTO redemptions
(redemption_id, member_id, redeemed_on, points)
VALUES
(1, 1, '2026-08-15', 300),
(2, 3, '2026-11-30', 400);


-- Step 9: Verify members

SELECT * FROM members;


-- Step 10: Verify purchases

SELECT * FROM purchases;


-- Step 11: Verify redemptions

SELECT * FROM redemptions;



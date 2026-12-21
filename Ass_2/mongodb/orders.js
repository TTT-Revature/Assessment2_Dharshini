
// Select database
use("customer_orders_db");

// Clear old data so the script can be executed again
db.customers.deleteMany({});
db.orders.deleteMany({});

// Insert customers
db.customers.insertMany([
    {
        _id: "C1",
        name: "Anita",
        city: "Chennai",
        segment: "GOLD",
        joined: ISODate("2024-05-01")
    },
    {
        _id: "C2",
        name: "Ravi",
        city: "Bengaluru",
        segment: "SILVER",
        joined: ISODate("2025-02-11")
    },
    {
        _id: "C3",
        name: "Meena",
        city: "Chennai",
        segment: "SILVER",
        joined: ISODate("2025-07-19")
    },
    {
        _id: "C4",
        name: "Karthik",
        city: "Hyderabad",
        segment: "BRONZE",
        joined: ISODate("2026-01-08")
    }
]);

// Insert orders
db.orders.insertMany([
    {
        _id: 9001,
        customer_id: "C1",
        date: ISODate("2026-10-02"),
        status: "DELIVERED",
        items: [
            { sku: "TS-1", qty: 2, price: 799 },
            { sku: "JN-4", qty: 1, price: 2199 }
        ]
    },
    {
        _id: 9002,
        customer_id: "C2",
        date: ISODate("2026-10-15"),
        status: "DELIVERED",
        items: [
            { sku: "SH-2", qty: 1, price: 3499 }
        ]
    },
    {
        _id: 9003,
        customer_id: "C1",
        date: ISODate("2026-11-05"),
        status: "RETURNED",
        items: [
            { sku: "JK-7", qty: 1, price: 4999 }
        ]
    },
    {
        _id: 9004,
        customer_id: "C3",
        date: ISODate("2026-11-21"),
        status: "DELIVERED",
        items: [
            { sku: "TS-1", qty: 3, price: 799 },
            { sku: "CP-3", qty: 2, price: 399 }
        ]
    },
    {
        _id: 9005,
        customer_id: "C2",
        date: ISODate("2026-12-03"),
        status: "DELIVERED",
        items: [
            { sku: "JN-4", qty: 2, price: 2199 },
            { sku: "TS-1", qty: 1, price: 799 }
        ]
    },
    {
        _id: 9006,
        customer_id: "C1",
        date: ISODate("2026-12-09"),
        status: "SHIPPED",
        items: [
            { sku: "SH-2", qty: 1, price: 3499 }
        ]
    }
]);

print("Customers inserted:");
printjson(db.customers.find().toArray());

print("Orders inserted:");
printjson(db.orders.find().toArray());

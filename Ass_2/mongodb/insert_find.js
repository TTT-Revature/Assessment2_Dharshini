
use("ProcurementDB");

// 1. Insert suppliers
db.suppliers.insertMany([
    {
        _id: "SUP1",
        name: "Agro Fresh",
        city: "Hosur",
        rating: 4.2
    },
    {
        _id: "SUP2",
        name: "Daily Dairy",
        city: "Erode",
        rating: 3.8
    },
    {
        _id: "SUP3",
        name: "CleanCo",
        city: "Chennai"
    },
    {
        _id: "SUP4",
        name: "Spice Route",
        city: "Salem",
        rating: 4.5
    }
]);

// 2. Insert purchase orders
db.purchase_orders.insertMany([
    {
        _id: "PO-901",
        supplier_id: "SUP1",
        ordered: ISODate("2026-12-01"),
        expected: ISODate("2026-12-04"),
        status: "RECEIVED",
        received_on: ISODate("2026-12-05"),
        lines: [
            { sku: "VEG-ONION", qty: 500, received: 500, unit_cost: 32 },
            { sku: "VEG-TOMATO", qty: 300, received: 280, unit_cost: 28 }
        ]
    },
    {
        _id: "PO-902",
        supplier_id: "SUP2",
        ordered: ISODate("2026-12-02"),
        expected: ISODate("2026-12-03"),
        status: "RECEIVED",
        received_on: ISODate("2026-12-03"),
        lines: [
            { sku: "DAIRY-MILK", qty: 800, received: 800, unit_cost: 27 }
        ]
    },
    {
        _id: "PO-903",
        supplier_id: "SUP1",
        ordered: ISODate("2026-12-08"),
        expected: ISODate("2026-12-11"),
        status: "PARTIAL",
        lines: [
            { sku: "VEG-POTATO", qty: 600, received: 350, unit_cost: 24 },
            { sku: "VEG-ONION", qty: 400, received: 0, unit_cost: 34 }
        ]
    },
    {
        _id: "PO-904",
        supplier_id: "SUP3",
        ordered: ISODate("2026-12-10"),
        expected: ISODate("2026-12-14"),
        status: "OPEN",
        lines: [
            { sku: "HK-DETERGENT", qty: 120, received: 0, unit_cost: 145 },
            { sku: "HK-PHENYL", qty: 80, received: 0, unit_cost: 60 }
        ]
    },
    {
        _id: "PO-905",
        supplier_id: "SUP2",
        ordered: ISODate("2026-12-12"),
        expected: ISODate("2026-12-13"),
        status: "CANCELLED",
        lines: [
            { sku: "DAIRY-CURD", qty: 200, received: 0, unit_cost: 40 }
        ]
    }
]);

// 3. Find purchase orders with short-delivered lines
db.purchase_orders.find({
    $expr: {
        $anyElementTrue: {
            $map: {
                input: "$lines",
                as: "line",
                in: {
                    $lt: ["$$line.received", "$$line.qty"]
                }
            }
        }
    }
});

// 4. Find OPEN or PARTIAL orders expected before December 16
db.purchase_orders.find({
    status: { $in: ["OPEN", "PARTIAL"] },
    expected: { $lt: ISODate("2026-12-16") }
});
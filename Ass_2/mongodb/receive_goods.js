
use("ProcurementDB");

// 1. Update both product quantities
db.purchase_orders.updateOne(
    { _id: "PO-903" },
    {
        $set: {
            "lines.$[potato].received": 600,
            "lines.$[onion].received": 400
        }
    },
    {
        arrayFilters: [
            { "potato.sku": "VEG-POTATO" },
            { "onion.sku": "VEG-ONION" }
        ]
    }
);

// 2. Change status only when all lines are fully received
db.purchase_orders.updateOne(
    {
        _id: "PO-903",
        $expr: {
            $allElementsTrue: {
                $map: {
                    input: "$lines",
                    as: "line",
                    in: {
                        $gte: ["$$line.received", "$$line.qty"]
                    }
                }
            }
        }
    },
    {
        $set: {
            status: "RECEIVED",
            received_on: new Date()
        }
    }
);

// 3. Verify updated order
db.purchase_orders.findOne({
    _id: "PO-903"
});

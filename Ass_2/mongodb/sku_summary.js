
use("ProcurementDB");

db.purchase_orders.aggregate([

    // 1. Exclude cancelled orders
    {
        $match: {
            status: { $ne: "CANCELLED" }
        }
    },

    // 2. Separate each line into individual documents
    {
        $unwind: "$lines"
    },

    // 3. Group products by SKU
    {
        $group: {
            _id: "$lines.sku",

            // Total ordered quantity
            total_ordered: {
                $sum: "$lines.qty"
            },

            // Total received quantity
            total_received: {
                $sum: "$lines.received"
            },

            // Total purchase cost
            total_cost: {
                $sum: {
                    $multiply: [
                        "$lines.qty",
                        "$lines.unit_cost"
                    ]
                }
            }
        }
    },

    // 4. Calculate weighted average unit cost
    {
        $project: {
            _id: 0,
            sku: "$_id",
            total_ordered: 1,
            total_received: 1,

            weighted_average_unit_cost: {
                $cond: [
                    { $gt: ["$total_ordered", 0] },
                    {
                        $divide: [
                            "$total_cost",
                            "$total_ordered"
                        ]
                    },
                    0
                ]
            }
        }
    },

    // 5. Sort by SKU
    {
        $sort: {
            sku: 1
        }
    }

]);

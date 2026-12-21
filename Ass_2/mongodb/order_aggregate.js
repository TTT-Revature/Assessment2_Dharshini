
use("ProcurementDB");

db.purchase_orders.aggregate([

    // Calculate ordered and received values
    {
        $project: {
            supplier_id: 1,
            status: 1,

            ordered_value: {
                $sum: {
                    $map: {
                        input: "$lines",
                        as: "line",
                        in: {
                            $multiply: [
                                "$$line.qty",
                                "$$line.unit_cost"
                            ]
                        }
                    }
                }
            },

            received_value: {
                $sum: {
                    $map: {
                        input: "$lines",
                        as: "line",
                        in: {
                            $multiply: [
                                "$$line.received",
                                "$$line.unit_cost"
                            ]
                        }
                    }
                }
            }
        }
    },

    // Calculate fill rate
    {
        $addFields: {
            fill_rate: {
                $cond: [
                    { $gt: ["$ordered_value", 0] },
                    {
                        $multiply: [
                            {
                                $divide: [
                                    "$received_value",
                                    "$ordered_value"
                                ]
                            },
                            100
                        ]
                    },
                    0
                ]
            }
        }
    }

]);

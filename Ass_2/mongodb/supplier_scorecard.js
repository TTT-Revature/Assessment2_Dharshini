
use("ProcurementDB");

db.suppliers.aggregate([

    // 1. Join suppliers with purchase orders
    {
        $lookup: {
            from: "purchase_orders",
            localField: "_id",
            foreignField: "supplier_id",
            as: "orders"
        }
    },

    // 2. Calculate supplier details
    {
        $project: {
            name: 1,
            city: 1,
            rating: 1,

            // Total number of orders
            order_count: {
                $size: "$orders"
            },

            // Number of cancelled orders
            cancelled_count: {
                $size: {
                    $filter: {
                        input: "$orders",
                        as: "order",
                        cond: {
                            $eq: ["$$order.status", "CANCELLED"]
                        }
                    }
                }
            },

            // Average fill rate excluding cancelled orders
            average_fill_rate: {
                $let: {
                    vars: {
                        validOrders: {
                            $filter: {
                                input: "$orders",
                                as: "order",
                                cond: {
                                    $ne: ["$$order.status", "CANCELLED"]
                                }
                            }
                        }
                    },
                    in: {
                        $cond: [
                            { $gt: [{ $size: "$$validOrders" }, 0] },
                            {
                                $avg: {
                                    $map: {
                                        input: "$$validOrders",
                                        as: "order",
                                        in: {
                                            $multiply: [
                                                {
                                                    $divide: [
                                                        {
                                                            $sum: {
                                                                $map: {
                                                                    input: "$$order.lines",
                                                                    as: "line",
                                                                    in: {
                                                                        $multiply: [
                                                                            "$$line.received",
                                                                            "$$line.unit_cost"
                                                                        ]
                                                                    }
                                                                }
                                                            }
                                                        },
                                                        {
                                                            $sum: {
                                                                $map: {
                                                                    input: "$$order.lines",
                                                                    as: "line",
                                                                    in: {
                                                                        $multiply: [
                                                                            "$$line.qty",
                                                                            "$$line.unit_cost"
                                                                        ]
                                                                    }
                                                                }
                                                            }
                                                        }
                                                    ]
                                                },
                                                100
                                            ]
                                        }
                                    }
                                }
                            },
                            0
                        ]
                    }
                }
            },

            // Number of completed orders
            completed_count: {
                $size: {
                    $filter: {
                        input: "$orders",
                        as: "order",
                        cond: {
                            $and: [
                                { $ne: ["$$order.status", "CANCELLED"] },
                                {
                                    $ne: [
                                        { $type: "$$order.received_on" },
                                        "missing"
                                    ]
                                }
                            ]
                        }
                    }
                }
            },

            // Number of orders received on time
            on_time_count: {
                $size: {
                    $filter: {
                        input: "$orders",
                        as: "order",
                        cond: {
                            $and: [
                                { $ne: ["$$order.status", "CANCELLED"] },
                                {
                                    $ne: [
                                        { $type: "$$order.received_on" },
                                        "missing"
                                    ]
                                },
                                {
                                    $lte: [
                                        "$$order.received_on",
                                        "$$order.expected"
                                    ]
                                }
                            ]
                        }
                    }
                }
            }
        }
    },

    // 3. Calculate on-time percentage
    {
        $addFields: {
            on_time_percentage: {
                $cond: [
                    { $gt: ["$completed_count", 0] },
                    {
                        $multiply: [
                            {
                                $divide: [
                                    "$on_time_count",
                                    "$completed_count"
                                ]
                            },
                            100
                        ]
                    },
                    0
                ]
            }
        }
    },

    // 4. Remove temporary fields
    {
        $project: {
            completed_count: 0,
            on_time_count: 0
        }
    },

    // 5. Save results into supplier_scorecard
    {
        $merge: {
            into: "supplier_scorecard",
            on: "_id",
            whenMatched: "replace",
            whenNotMatched: "insert"
        }
    }

]);

// 6. Display supplier scorecard
db.supplier_scorecard.find();

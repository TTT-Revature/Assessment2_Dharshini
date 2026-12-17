SELLER_STATE = "TN"
catalog = {
    "P100": {"name": "Basmati Rice 5kg", "price": "640.00",   "hsn": "1006", "gst": 5},
    "P200": {"name": "Sunflower Oil 1L", "price": "165.00",   "hsn": "1512", "gst": 5},
    "P300": {"name": "Toothpaste 150g",  "price": "98.00",    "hsn": "3306", "gst": 18},
    "P400": {"name": "LED TV 43in",      "price": "26990.00", "hsn": "8528", "gst": 28},
    "P500": {"name": "Notebook A4",      "price": "55.00",    "hsn": "4820", "gst": 12},
}
orders = [
    {"invoice": "INV-001", "customer": "Ravi Traders", "state": "TN",
     "items": [("P100", 2), ("P300", 3), ("P500", 10)]},
    {"invoice": "INV-002", "customer": "Meena Stores", "state": "KA",
     "items": [("P400", 1), ("P200", "4")]},          # quantity as text
    {"invoice": "INV-003", "customer": "Kumar and Sons", "state": "TN",
     "items": [("P200", 6), ("P999", 1)]},             # unknown product code
    {"invoice": "INV-004", "customer": "Joy Mart", "state": "TN",
     "items": [("P300", 0)]},                          # zero quantity
]
DISCOUNT_RATE = "0.02"        # on taxable value when it exceeds DISCOUNT_THRESHOLD
DISCOUNT_THRESHOLD = "25000"
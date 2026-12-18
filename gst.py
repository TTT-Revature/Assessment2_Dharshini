from decimal import Decimal, ROUND_HALF_UP
from invoice_data import catalog, SELLER_STATE

def round_paise(value):
    return value.quantize(Decimal("0.01"),rounding=ROUND_HALF_UP)

def calculate_gst(order):
    cgst = Decimal("0.00")
    sgst = Decimal("0.00")
    igst = Decimal("0.00")
    for code, qty in order["items"]:
        price = Decimal(catalog[code]["price"])
        rate = Decimal(str(catalog[code]["gst"]))
        amount = price * qty
        if order["state"] == SELLER_STATE:
            half_rate = rate / Decimal("2")
            cgst += round_paise(amount * half_rate / 100)
            sgst += round_paise(amount * half_rate / 100)
        else:
            igst += round_paise(amount * rate / 100)
    return {
        "CGST": cgst,
        "SGST": sgst,
        "IGST": igst,
        "Total GST": cgst + sgst + igst
    }


from decimal import Decimal, ROUND_HALF_UP
from invoice_data import catalog, DISCOUNT_RATE, DISCOUNT_THRESHOLD
from gst import round_paise


def calculate_invoice(order):
    subtotal = Decimal("0.00")
    for code, qty in order["items"]:
        price = Decimal(catalog[code]["price"])
        subtotal += price * qty
    discount = Decimal("0.00")
    if subtotal > Decimal(DISCOUNT_THRESHOLD):
        discount = round_paise(subtotal * Decimal(DISCOUNT_RATE))
    taxable_value = subtotal - discount

    # Distribute discount across product lines
    apply_discount = subtotal > Decimal(DISCOUNT_THRESHOLD)
    cgst = Decimal("0.00")
    sgst = Decimal("0.00")
    igst = Decimal("0.00")
    tax_summary = {}
    lines = []
    for code, qty in order["items"]:
        product = catalog[code]
        price = Decimal(product["price"])
        rate = Decimal(str(product["gst"]))
        amount = price * qty
        line_discount = Decimal("0.00")
        if apply_discount:
            line_discount = round_paise(amount * Decimal(DISCOUNT_RATE))
        taxable = amount - line_discount
        if order["state"] == "TN":
            half_rate = rate / Decimal("2")
            line_cgst = round_paise(taxable * half_rate / 100)
            line_sgst = round_paise(taxable * half_rate / 100)
            line_igst = Decimal("0.00")
        else:
            line_cgst = Decimal("0.00")
            line_sgst = Decimal("0.00")
            line_igst = round_paise(taxable * rate / 100)
        cgst += line_cgst
        sgst += line_sgst
        igst += line_igst

        if rate not in tax_summary:
            tax_summary[rate] = {"taxable": Decimal("0.00"),"CGST": Decimal("0.00"),"SGST": Decimal("0.00"),"IGST": Decimal("0.00")}

        tax_summary[rate]["taxable"] += taxable
        tax_summary[rate]["CGST"] += line_cgst
        tax_summary[rate]["SGST"] += line_sgst
        tax_summary[rate]["IGST"] += line_igst

        lines.append({"name": product["name"],"qty": qty,"price": price,"gst": rate,"taxable": taxable})

    # Use the actual sum of line taxable values
    taxable_value = sum((line["taxable"] for line in lines),Decimal("0.00"))

    total_gst = cgst + sgst + igst

    exact_total = taxable_value + total_gst

    grand_total = exact_total.quantize(Decimal("1"),rounding=ROUND_HALF_UP)

    round_off = grand_total - exact_total

    return {
        "invoice": order["invoice"],
        "customer": order["customer"],
        "state": order["state"],
        "subtotal": subtotal,
        "discount": discount,
        "taxable": taxable_value,
        "lines": lines,
        "tax_summary": tax_summary,
        "CGST": cgst,
        "SGST": sgst,
        "IGST": igst,
        "total_gst": total_gst,
        "round_off": round_off,
        "grand_total": grand_total
    }

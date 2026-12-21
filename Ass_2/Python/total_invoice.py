
from decimal import Decimal, ROUND_HALF_UP
from invoice_data import DISCOUNT_RATE, DISCOUNT_THRESHOLD


# Function 1: Apply discount before GST
def apply_discount(invoice):

    total_taxable = invoice["total_taxable_value"]

    discount_rate = Decimal(DISCOUNT_RATE)
    threshold = Decimal(DISCOUNT_THRESHOLD)

    discount_total = Decimal("0.00")

    # Apply discount only when taxable value exceeds threshold
    if total_taxable > threshold:

        for line in invoice["valid_lines"]:

            discount = (
                line["taxable_value"] * discount_rate
            ).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

            line["discount"] = discount

            line["taxable_after_discount"] = (
                line["taxable_value"] - discount
            )

            discount_total = discount_total + discount

    else:

        for line in invoice["valid_lines"]:

            line["discount"] = Decimal("0.00")
            line["taxable_after_discount"] = line["taxable_value"]

    invoice["discount_total"] = discount_total

    invoice["taxable_after_discount"] = (
        total_taxable - discount_total
    )

    return invoice


# Function 2: Calculate invoice totals and GST summary
def calculate_invoice_totals(invoice):

    taxable_total = invoice["taxable_after_discount"]

    cgst_total = Decimal("0.00")
    sgst_total = Decimal("0.00")
    igst_total = Decimal("0.00")

    # Dictionary to group values by GST rate
    gst_summary = {}

    for line in invoice["valid_lines"]:

        rate = line["gst"]

        # Create a group if this GST rate is not present
        if rate not in gst_summary:

            gst_summary[rate] = {
                "taxable_value": Decimal("0.00"),
                "cgst": Decimal("0.00"),
                "sgst": Decimal("0.00"),
                "igst": Decimal("0.00"),
                "total_gst": Decimal("0.00")
            }

        # Add this product's values to its GST group
        gst_summary[rate]["taxable_value"] += line["taxable_after_discount"]
        gst_summary[rate]["cgst"] += line["cgst"]
        gst_summary[rate]["sgst"] += line["sgst"]
        gst_summary[rate]["igst"] += line["igst"]
        gst_summary[rate]["total_gst"] += line["total_gst"]

        # Add taxes to invoice totals
        cgst_total += line["cgst"]
        sgst_total += line["sgst"]
        igst_total += line["igst"]

    # Calculate amount before round-off
    amount_before_roundoff = (
        taxable_total + cgst_total + sgst_total + igst_total
    )

    # Round grand total to nearest rupee
    grand_total = amount_before_roundoff.quantize(
        Decimal("1"),
        rounding=ROUND_HALF_UP
    )

    # Calculate round-off difference
    round_off = grand_total - amount_before_roundoff

    # Store invoice totals
    invoice["gst_summary"] = gst_summary
    invoice["cgst_total"] = cgst_total
    invoice["sgst_total"] = sgst_total
    invoice["igst_total"] = igst_total
    invoice["amount_before_roundoff"] = amount_before_roundoff
    invoice["round_off"] = round_off
    invoice["grand_total"] = grand_total

    return invoice

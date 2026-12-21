
from decimal import Decimal, ROUND_HALF_UP
from invoice_data import SELLER_STATE


# Calculate GST for one invoice
def calculate_gst(invoice):

    for line in invoice["valid_lines"]:

        taxable_value = line["taxable_value"]

        gst_rate = Decimal(str(line["gst"]))

        # Check whether seller and customer are in the same state
        if invoice["state"] == SELLER_STATE:

            # Intra-state sale: CGST and SGST
            half_rate = gst_rate / Decimal("2")

            cgst = (
                taxable_value * half_rate / Decimal("100")
            ).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

            sgst = (
                taxable_value * half_rate / Decimal("100")
            ).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

            igst = Decimal("0.00")

        else:

            # Inter-state sale: IGST
            igst = (
                taxable_value * gst_rate / Decimal("100")
            ).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

            cgst = Decimal("0.00")
            sgst = Decimal("0.00")

        # Store GST amounts in the product line
        line["cgst"] = cgst
        line["sgst"] = sgst
        line["igst"] = igst

        line["total_gst"] = cgst + sgst + igst

        # Calculate final line amount
        line["line_total"] = taxable_value + line["total_gst"]

    return invoice

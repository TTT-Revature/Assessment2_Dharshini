
from decimal import Decimal


def print_daily_register(results):

    # Initialize totals
    invoice_count = 0

    taxable_total = Decimal("0.00")
    cgst_total = Decimal("0.00")
    sgst_total = Decimal("0.00")
    igst_total = Decimal("0.00")
    grand_total = Decimal("0.00")

    rejected_invoice_count = 0

    # Read every processed invoice
    for invoice in results:

        if invoice["status"] == "ACCEPTED":

            invoice_count += 1

            taxable_total += invoice["taxable_after_discount"]
            cgst_total += invoice["cgst_total"]
            sgst_total += invoice["sgst_total"]
            igst_total += invoice["igst_total"]
            grand_total += invoice["grand_total"]

        else:
            rejected_invoice_count += 1

    # Print daily summary
    print("\n")
    print("=" * 55)
    print("                 DAILY REGISTER")
    print("=" * 55)

    print(f"Accepted Invoices       : {invoice_count}")
    print(f"Rejected Invoices       : {rejected_invoice_count}")

    print("-" * 55)

    print(f"Total Taxable Value     : Rs. {taxable_total:.2f}")
    print(f"Total CGST              : Rs. {cgst_total:.2f}")
    print(f"Total SGST              : Rs. {sgst_total:.2f}")
    print(f"Total IGST              : Rs. {igst_total:.2f}")

    print("-" * 55)

    print(f"Grand Total             : Rs. {grand_total:.2f}")

    print("=" * 55)

    # Print rejected invoices and lines
    print("\nREJECTED INVOICES AND LINES")
    print("-" * 55)

    for invoice in results:

        if invoice["status"] == "REJECTED":

            print("\nInvoice:", invoice["invoice"])
            print("Customer:", invoice["customer"])
            print("Reason: No valid product lines")

        # Display individual rejected product lines
        for line in invoice["rejected_lines"]:

            print(
                "Rejected Product:",
                line["product_code"],
                "| Quantity:",
                line["quantity"],
                "| Reason:",
                line["reason"]
            )

    print("-" * 55)

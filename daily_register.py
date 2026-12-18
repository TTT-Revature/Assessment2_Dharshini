
from decimal import Decimal

def daily_register(results, rejected_lines, rejected_invoices):
    total_taxable = Decimal("0.00")
    total_cgst = Decimal("0.00")
    total_sgst = Decimal("0.00")
    total_igst = Decimal("0.00")
    grand_total = Decimal("0.00")

    for invoice in results:
        total_taxable += invoice["taxable"]
        total_cgst += invoice["CGST"]
        total_sgst += invoice["SGST"]
        total_igst += invoice["IGST"]
        grand_total += invoice["grand_total"]

    print("Number of Invoices:", len(results))
    print(f"Total Taxable Value: {total_taxable:.2f}")
    print(f"Total CGST: {total_cgst:.2f}")
    print(f"Total SGST: {total_sgst:.2f}")
    print(f"Total IGST: {total_igst:.2f}")
    print(f"Grand Total: {grand_total:.2f}")
    print("\nRejected Lines:")

    for line in rejected_lines:
        print("-", line)
    print("\nRejected Invoices:")
    for invoice in rejected_invoices:
        print("-", invoice)

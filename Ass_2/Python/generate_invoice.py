
from pathlib import Path


def generate_invoice_file(invoice):

    # Create invoices folder
    folder = Path("invoices")
    folder.mkdir(exist_ok=True)

    # Create invoice filename
    file_path = folder / f"{invoice['invoice']}.txt"

    # Open file in write mode
    with open(file_path, "w", encoding="utf-8") as file:

        file.write("=" * 75 + "\n")
        file.write("                    GST TAX INVOICE\n")
        file.write("=" * 75 + "\n")

        file.write(f"Invoice Number : {invoice['invoice']}\n")
        file.write(f"Customer       : {invoice['customer']}\n")
        file.write(f"Customer State : {invoice['state']}\n")

        file.write("-" * 75 + "\n")

        # Print product table headings
        file.write(
            f"{'Product':<12}"
            f"{'Quantity':>8}"
            f"{'Price':>12}"
            f"{'Taxable':>12}"
            f"{'GST':>8}"
            f"{'Total':>12}\n"
        )

        file.write("-" * 75 + "\n")

        # Print each product
        for line in invoice["valid_lines"]:

            file.write(
                f"{line['product_code']:<12}"
                f"{line['quantity']:>8}"
                f"{line['price']:>12.2f}"
                f"{line['taxable_after_discount']:>12.2f}"
                f"{line['gst']:>8}%"
                f"{line['line_total']:>12.2f}\n"
            )

        file.write("-" * 75 + "\n")

        # Print GST summary
        file.write("\nGST SUMMARY\n")
        file.write("-" * 75 + "\n")

        file.write(
            f"{'GST Rate':<12}"
            f"{'Taxable':>15}"
            f"{'CGST':>15}"
            f"{'SGST':>15}"
            f"{'IGST':>15}\n"
        )

        for rate, summary in invoice["gst_summary"].items():

            file.write(
                f"{str(rate) + '%':<12}"
                f"{summary['taxable_value']:>15.2f}"
                f"{summary['cgst']:>15.2f}"
                f"{summary['sgst']:>15.2f}"
                f"{summary['igst']:>15.2f}\n"
            )

        file.write("-" * 75 + "\n")

        # Print invoice totals
        file.write(f"Original Taxable Value : Rs. {invoice['total_taxable_value']:.2f}\n")
        file.write(f"Discount               : Rs. {invoice['discount_total']:.2f}\n")
        file.write(f"Taxable After Discount : Rs. {invoice['taxable_after_discount']:.2f}\n")
        file.write(f"Total CGST             : Rs. {invoice['cgst_total']:.2f}\n")
        file.write(f"Total SGST             : Rs. {invoice['sgst_total']:.2f}\n")
        file.write(f"Total IGST             : Rs. {invoice['igst_total']:.2f}\n")
        file.write(f"Amount Before Roundoff : Rs. {invoice['amount_before_roundoff']:.2f}\n")
        file.write(f"Round Off              : Rs. {invoice['round_off']:.2f}\n")

        file.write("=" * 75 + "\n")
        file.write(f"GRAND TOTAL            : Rs. {invoice['grand_total']:.2f}\n")
        file.write("=" * 75 + "\n")

    print("Invoice saved:", file_path)


from pathlib import Path


def save_invoice(invoice):
    folder = Path("invoices")
    folder.mkdir(exist_ok=True)

    file_path = folder / f'{invoice["invoice"]}.txt'

    with open(file_path, "w", encoding="utf-8") as file:
        file.write("4. GST INVOICE\n")
        file.write(f'Invoice: {invoice["invoice"]}\n')
        file.write(f'Customer: {invoice["customer"]}\n')
        file.write(f'State: {invoice["state"]}\n')
        file.write("-" * 75 + "\n")
        file.write(f'{"Product":<25} {"Qty":>5} {"Price":>10} 'f'{"GST":>6} {"Taxable":>12}\n')
        file.write("-" * 75 + "\n")

        for line in invoice["lines"]:
            file.write(f'{line["name"]:<25} 'f'{line["qty"]:>5} 'f'{line["price"]:>10.2f} 'f'{line["gst"]:>6} 'f'{line["taxable"]:>12.2f}\n')
        file.write("-" * 75 + "\n")
        file.write(f'Subtotal: {invoice["subtotal"]:.2f}\n')
        file.write(f'Discount: {invoice["discount"]:.2f}\n')
        file.write(f'Taxable Value: {invoice["taxable"]:.2f}\n')
        file.write("\n 3. GST SUMMARY\n")

        for rate, details in sorted(invoice["tax_summary"].items()):
            file.write(f"\nGST Rate: {rate}%\n")
            for tax_name in ["taxable", "CGST", "SGST", "IGST"]:
                file.write(f'{tax_name}: {details[tax_name]:.2f}\n')

        file.write(f'\nTotal CGST: {invoice["CGST"]:.2f}\n')
        file.write(f'Total SGST: {invoice["SGST"]:.2f}\n')
        file.write(f'Total IGST: {invoice["IGST"]:.2f}\n')
        file.write(f'Total GST: {invoice["total_gst"]:.2f}\n')
        file.write(f'Round Off: {invoice["round_off"]:.2f}\n')

        file.write("=" * 75 + "\n")

        file.write(
            f'GRAND TOTAL: Rs. {invoice["grand_total"]:.2f}\n'
        )

    print(" 4. Saved:", file_path)


from invoice_data import catalog

def validate_orders(orders):

    valid_orders = []
    rejected_lines = []
    rejected_invoices = []

    for order in orders:
        valid_items = []

        for code, qty in order["items"]:

            if code not in catalog:
                rejected_lines.append(f'{order["invoice"]} - {code}: Unknown product')
                continue

            try:
                qty = int(qty)

                if qty <= 0:
                    rejected_lines.append(f'{order["invoice"]} - {code}: Invalid quantity')
                    continue

            except (ValueError, TypeError):
                rejected_lines.append(f'{order["invoice"]} - {code}: Invalid quantity')
                continue

            valid_items.append((code, qty))

        if not valid_items:
            rejected_invoices.append(f'{order["invoice"]}: No valid items')
        else:
            new_order = order.copy()
            new_order["items"] = valid_items
            valid_orders.append(new_order)

            # Print valid items
            print("\nInvoice:", order["invoice"])
            print("Customer:", order["customer"])
            print("Valid Items:")

            for code, qty in valid_items:
                print(code,"-",catalog[code]["name"],"- Quantity:",qty)

    return valid_orders, rejected_lines, rejected_invoices

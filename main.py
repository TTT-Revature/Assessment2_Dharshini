
from invoice_data import orders

from validation import validate_orders
from gst import calculate_gst
from invoice import calculate_invoice
from save_invoice import save_invoice
from daily_register import daily_register

# Task 1: Validate orders
valid_orders, rejected_lines, rejected_invoices = validate_orders(orders)

# Task 2: Calculate GST
print("\n 2. GST SUMMARY")

for order in valid_orders:
    print(order["invoice"], calculate_gst(order))


# Task 3: Calculate invoice totals
results = []

for order in valid_orders:
    invoice = calculate_invoice(order)
    results.append(invoice)


# Task 4: Save invoices
print("\n SAVING INVOICES")

for invoice in results:
    save_invoice(invoice)

# Task 5: Print daily register
print("\n 5. Daily Register")
daily_register(
    results,
    rejected_lines,
    rejected_invoices
)

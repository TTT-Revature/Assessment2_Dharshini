from invoice_data import orders
from validate import validate_invoice
from calculate_gst import calculate_gst
from total_invoice import apply_discount, calculate_invoice_totals
from generate_invoice import generate_invoice_file
from daily_register import print_daily_register

# Store all processed invoices
results = []

# Process every customer order
for order in orders:

    print("\nProcessing:", order["invoice"])

    # TASK 1: Validate invoice
    invoice = validate_invoice(order)

    # Continue only if invoice has valid products
    if invoice["status"] == "ACCEPTED":

        # TASK 3: Apply discount before GST
        invoice = apply_discount(invoice)

        # TASK 2: Calculate GST
        invoice = calculate_gst(invoice)

        # TASK 3: Calculate invoice totals
        invoice = calculate_invoice_totals(invoice)

        # TASK 4: Generate invoice text file
        generate_invoice_file(invoice)

    else:
        print("Invoice rejected:", invoice["invoice"])

    # Store accepted and rejected invoices
    results.append(invoice)


# TASK 5: Print daily register
print_daily_register(results)

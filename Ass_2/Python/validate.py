
from decimal import Decimal
from invoice_data import catalog


def validate_invoice(order):

    valid_lines = []
    rejected_lines = []
    total = Decimal("0.00")

    # Read each product from the order
    for item in order["items"]:

        product_code = item[0]
        quantity = item[1]

        # Constraint 1: Check whether product exists
        if product_code not in catalog:
            rejected_lines.append({
                "product_code": product_code,
                "quantity": quantity,
                "reason": "Unknown product code"
            })
            continue

        # Constraint 2: Convert numeric string to integer
        if isinstance(quantity, str):
            quantity = quantity.strip()
            if quantity.isdigit():
                quantity = int(quantity)

            else:
                rejected_lines.append({
                    "product_code": product_code,
                    "quantity": quantity,
                    "reason": "Quantity must be a positive integer"
                })

                continue

        # Constraint 3: Quantity must be an integer, not a boolean
        if isinstance(quantity, bool) or not isinstance(quantity, int):

            rejected_lines.append({
                "product_code": product_code,
                "quantity": quantity,
                "reason": "Quantity must be a positive integer"
            })

            continue

        # Constraint 4: Quantity must be greater than zero
        if quantity <= 0:

            rejected_lines.append({
                "product_code": product_code,
                "quantity": quantity,
                "reason": "Quantity must be greater than zero"
            })

            continue

        # Constraint 5: Calculate taxable value using Decimal
        price = Decimal(catalog[product_code]["price"])

        taxable_value = price * Decimal(quantity)

        # Store valid product details
        valid_lines.append({
            "product_code": product_code,
            "product_name": catalog[product_code]["name"],
            "quantity": quantity,
            "price": price,
            "hsn": catalog[product_code]["hsn"],
            "gst": catalog[product_code]["gst"],
            "taxable_value": taxable_value
        })

        total = total + taxable_value

    # Constraint 6: Reject invoice if no valid products exist
    if len(valid_lines) == 0:
        status = "REJECTED"
    else:
        status = "ACCEPTED"

    # Return invoice result
    return {
        "invoice": order["invoice"],
        "customer": order["customer"],
        "state": order["state"],
        "status": status,
        "valid_lines": valid_lines,
        "rejected_lines": rejected_lines,
        "total_taxable_value": total
    }

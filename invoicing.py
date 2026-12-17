from decimal import Decimal, ROUND_HALF_UP
from invoice_data import *


def round_paise(val):
  return val.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


# 1. Validation
def validate(orders):
  valid_orders = []
  rejected_lines = []
  rejected_invoices = []

  for order in orders:
    inv_id = order["invoice"]
    valid_items = []

    for product, qty in order["items"]:
      if product not in catalog:
        rejected_lines.append(f"{inv_id} - {product}: Unknown product")
        continue

      try:
        qty_int = int(qty)
        if qty_int <= 0:
          rejected_lines.append(f"{inv_id} - {product}: Invalid quantity")
          continue
      except ValueError:
        rejected_lines.append(f"{inv_id} - {product}: Non-numeric quantity")
        continue

      valid_items.append((product, qty_int))

    if not valid_items:
      rejected_invoices.append(f"{inv_id}: No valid items")
    else:
      clean_order = order.copy()
      clean_order["items"] = valid_items
      valid_orders.append(clean_order)

  return valid_orders, rejected_lines, rejected_invoices


# 2. Compute GST
def gst(catalog, valid_orders, seller_state="TN"):
  results = {}
  for order in valid_orders:
    cgst = Decimal("0.00")
    sgst = Decimal("0.00")
    igst = Decimal("0.00")

    for code, qty in order["items"]:
      price = Decimal(catalog[code]["price"])
      rate = Decimal(catalog[code]["gst"])
      amount = price * qty

      if order["state"] == seller_state:
        half_rate = rate / Decimal("2")
        cgst += round_paise(amount * half_rate / Decimal("100"))
        sgst += round_paise(amount * half_rate / Decimal("100"))
      else:
        igst += round_paise(amount * rate / Decimal("100"))

    results[order["invoice"]] = {
        "CGST": cgst,
        "SGST": sgst,
        "IGST": igst,
        "Total GST": cgst + sgst + igst,
    }
  return results


# 5. Register
def register(
    catalog, valid_orders, rejected_lines, rejected_invoices, seller_state="TN"
):
  threshold = Decimal(DISCOUNT_THRESHOLD)
  disc_rate = Decimal(DISCOUNT_RATE)

  total_taxable = Decimal("0.00")
  total_cgst = Decimal("0.00")
  total_sgst = Decimal("0.00")
  total_igst = Decimal("0.00")
  grand_total = Decimal("0")

  for order in valid_orders:
    subtotal = sum(
        Decimal(catalog[code]["price"]) * qty for code, qty in order["items"]
    )
    discount = round_paise(subtotal * disc_rate) if subtotal > threshold else Decimal("0.00")
    inv_taxable = subtotal - discount

    inv_cgst = Decimal("0.00")
    inv_sgst = Decimal("0.00")
    inv_igst = Decimal("0.00")

    for code, qty in order["items"]:
      amount = Decimal(catalog[code]["price"]) * qty
      if discount > 0:
        amount = amount * (Decimal("1") - disc_rate)
      rate = Decimal(catalog[code]["gst"])

      if order["state"] == seller_state:
        half_rate = rate / Decimal("2")
        inv_cgst += round_paise(amount * half_rate / Decimal("100"))
        inv_sgst += round_paise(amount * half_rate / Decimal("100"))
      else:
        inv_igst += round_paise(amount * rate / Decimal("100"))

    inv_total = (inv_taxable + inv_cgst + inv_sgst + inv_igst).quantize(
        Decimal("1"), rounding=ROUND_HALF_UP
    )

    total_taxable += inv_taxable
    total_cgst += inv_cgst
    total_sgst += inv_sgst
    total_igst += inv_igst
    grand_total += inv_total

  print("5. DAILY REGISTER")
  print("Valid Invoices:", len(valid_orders))
  print("Total Taxable Value:", total_taxable)
  print("Total CGST:", total_cgst)
  print("Total SGST:", total_sgst)
  print("Total IGST:", total_igst)
  print("Grand Total:", grand_total)

  print("\nRejected Lines:")
  for line in rejected_lines:
    print("-", line)

  print("\nRejected Invoices:")
  for inv in rejected_invoices:
    print("-", inv)


# Main block
if __name__ == "__main__":
  valid_orders, rejected_lines, rejected_invoices = validate(orders)

  print("--- 1. GST SUMMARY ---")
  gst_summary = gst(catalog, valid_orders, SELLER_STATE)
  for inv, taxes in gst_summary.items():
    print(inv, taxes)

  print()
  register(
      catalog, valid_orders, rejected_lines, rejected_invoices, SELLER_STATE
  )

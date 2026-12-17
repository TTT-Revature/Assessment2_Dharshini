from invoice_data import *

# 3. Calculate Invoice 
def invoice(catalog, orders, seller_state="TN", thres_dis=5000):
  for order in orders:
    subtotal = 0
    for item in order["items"]:
      code = item[0]
      qty = item[1]
      if code in catalog and qty > 0:
        subtotal = subtotal + (catalog[code]["price"] * qty)

    if subtotal > thres_dis:
      discount = subtotal * 0.02
    else:
      discount = 0

    taxable_value = subtotal - discount

    rates = []
    tax_amounts = []
    total_gst = 0

    for item in order["items"]:
      code = item[0]
      qty = item[1]

      if code in catalog and qty > 0:
        amount = catalog[code]["price"] * qty
        rate = catalog[code]["gst"]

        if discount > 0:
          amount = amount * 0.98

        tax = amount * (rate / 100)
        total_gst = total_gst + tax
        #tax 
        if rate in rates:
          index = rates.index(rate)
          tax_amounts[index] = tax_amounts[index] + tax
        else:
          rates.append(rate)
          tax_amounts.append(tax)


    exact_total = taxable_value + total_gst
    grand_total = round(exact_total)
    round_off = grand_total - exact_total

  
    print("Invoice:", order["invoice"], "| State:", order["state"])
    print("Subtotal:", round(subtotal, 2))
    print("Discount:", round(discount, 2))
    print("Taxable Value:", round(taxable_value, 2))

    for i in range(len(rates)):
      if order["state"] == seller_state:
        half_tax = tax_amounts[i] / 2
        print("  GST",rates[i],"% -> CGST:",round(half_tax, 2),"SGST:",round(half_tax, 2),)
      else:
        print("  GST", rates[i], "% -> IGST:", round(tax_amounts[i], 2))

    print("Total GST:", round(total_gst, 2))
    print("Round Off:", round(round_off, 2))
    print("Grand Total:", grand_total)

invoice(catalog, orders)
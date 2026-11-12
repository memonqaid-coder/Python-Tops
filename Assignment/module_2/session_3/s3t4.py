items = [
    "Basmati Rice (1 kg)",
    "Toor Dal (1 kg)",
    "Sunflower Oil (1 L)",
    "Sugar (1 kg)",
    "Tea Powder (250 g)",
    "Wheat Flour / Atta (5 kg)",
    "Turmeric Powder (200 g)",
    "Almonds (250 g)",
]

prices = [112.75, 145.50, 134.25, 44.00, 98.50, 225.75, 49.50, 240.00]
qty = [2, 1, 2, 3, 1, 1, 2, 1]

GST_RATE = 0.05
line_totals = []
subtotal = 0.0
total_gst = 0.0

print("--- Kirana Store Bill (5% GST Inclusive) ---")

for item, price, q in zip(items, prices, qty):
  base_amount = round(price * q, 2)
  gst_amount = round(base_amount * GST_RATE, 2)
  gst_inclusive_line = round(base_amount + gst_amount, 2)

  line_totals.append(gst_inclusive_line)
  subtotal = round(subtotal + base_amount, 2)
  total_gst = round(total_gst + gst_amount, 2)

  print(
      f"{item}: ₹{price} x {q} = ₹{base_amount:.2f} (+ ₹{gst_amount:.2f} GST)"
      f" -> ₹{gst_inclusive_line:.2f}"
  )

bill_total = round(sum(line_totals), 2)

print("-" * 55)
print(f"Subtotal (before GST): ₹{subtotal:.2f}")
print(f"Total GST (5%):        ₹{total_gst:.2f}")
print(f"Bill Total:            ₹{bill_total:.2f}")

amount_name_pairs = list(zip(line_totals, items))
sorted_items = sorted(amount_name_pairs, reverse=True)

print("\n--- Top 3 Costliest Items ---")
for amount, name in sorted_items[:3]:
  print(f"{name}: ₹{amount:.2f}")

premium_items = []
for item, price in zip(items, prices):
  if price > 100:
    premium_items.append(item)

premium_items.sort()

print("\n--- Premium Items (Price > ₹100) ---")
for p_item in premium_items:
  print(p_item)
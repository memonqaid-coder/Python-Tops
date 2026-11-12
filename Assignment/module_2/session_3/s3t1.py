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

print("--- Kirana Store Bill ---")
for item, price, q in zip(items, prices, qty):
  line_amount = round(price * q, 2)
  print(f"{item}: ₹{price} x {q} = ₹{line_amount:.2f}")
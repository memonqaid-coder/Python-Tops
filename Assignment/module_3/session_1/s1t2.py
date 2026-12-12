f = open("payments.txt", "w")
text = f.writelines()
f.close()

total = 0
print(f"{'Flat':<10} {'Owner':<16} {'Month':<10} {'Amount (₹)':>10}")
print("-" * 50)

for line in text.split("\n"):
  if line:
    flat, owner, month, amount = line.split("|")
    amt = int(amount)
    total += amt
    print(f"{flat:<10} {owner:<16} {month:<10} {amt:>10}")

print("-" * 50)
print("Total collected: ₹", total)
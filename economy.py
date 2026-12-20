#ai:no
items = []
with open("acnh_items.csv", "r",encoding="utf-8") as f:
    for line in f:
        items.append(line.strip().split(","))

header = items.pop(0)

def top(counts, n):
    pairs = []
    for key in counts:
        pairs.append((counts[key], key))
    pairs.sort(reverse=True)
    for i in range(n):
        count, key = pairs[i]
        print(f"{i+1}. {key:<45} {count:>10,}")

C = header.index("category")

category_counts = {}

for item in items:
    categories = item[C]
    if categories in category_counts:
        category_counts[categories] += 1
    else:
        category_counts[categories] = 1

print("CATEGORIES")
top(category_counts,5)

N = header.index("name")
B = header.index("buy")
price={}
for item in items:
    name= item[N]
    buy_price = item[B]
    if buy_price != "NA":
        price[name]= int(buy_price)
print("ITEMS:")
top(price,5)
#ai:yes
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
S = header.index("sell")

sell_totals = {}
sell_counts = {}
for item in items:
    category = item[C]
    sell_price = item[S]
    if sell_price !="NA":
        value = int(sell_price)
        if category in sell_totals:
            sell_totals[category] += value
            sell_counts[category] += 1
        else:
            sell_totals[category] = value
            sell_counts[category] = 1

average_sell= {}
for category in sell_totals:
    average_sell[category] = round(sell_totals[category] / sell_counts[category], 2)
print("MOST VALUEABLE CATEGORIES")
top(average_sell,5)

pairs = []
for category, average in average_sell.items():
    pairs.append((average,category))

print("LEAST VALUEABLE CATEGORIES")

pairs.sort()
for i in range(5):
    average,category = pairs[i]
    print(f"{i+1}. {category:<45} {average:>8.2f}")

    the_rule = {}
for item in items:
    sell_price = item[S]
    buy_price = item[B]
    if sell_price !="NA" and buy_price !="NA":
        rule = round(int(sell_price)/int(buy_price),2)
        if rule in the_rule:
            the_rule[rule] +=1
        else:
            the_rule[rule] = 1

print("SELL/BUY RATIOS:")
top(the_rule,len(the_rule))

target="Wallpaper"
category_prices = {}

for item in items:
    category = item[C]
    name = item[N]
    buy_price = item[B]
    if category == target and buy_price!="NA":
        category_prices[name] = int(buy_price)

print(f"TOP 5 MOST EXPENSIVE IN {target.upper()}:")
top(category_prices,5)

print("="*80)
print(f"{"ANIMAL CROSSING ITEM REPORT":^80}")
print("="*80)
print(f"{"THE 5 CATEGORIES WITH THE MOST ITEMS":<20}")
top(category_counts,5)
print("-"*80)
print(f"{"THE MOST EXPENSIVE 5 ITEMS":<20}")
top(price,5)
print("-"*80)
print(f"{"AVERAGE SELL FOR CATEGORIES":<20}")
print(f"{"MOST VALUEABLE:":<20}")
top(average_sell,5)
print(f"{"LEAST VALUEABLE:":<20}")
for i in range(5):
    average,category = pairs[i]
    print(f"{i+1}. {category:<45} {average:>8.2f}")
print("-"*80)
print(f"{"THE 25% RESALE RULE":<20}")
top(the_rule,len(the_rule))
print("-"*80)
print(f"{"THE MOST EXPENSIVE 5 WALLPAPERS":<20}")
top(category_prices,5)
print("="*80)
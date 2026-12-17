import statistics 

#windsor homecoming dresses that sold (demo data i typed in)
listings =[
    {"title": "Windsor Satin Hoco Dress", "price": 25, "shipping":7},
    {"title": "Windsor Corset Hoco Dress", "price": 30, "shipping":5},
    {"title": "Windsor Sequin Hoco Dress", "price": 20, "shipping":6},
    {"title": "Windsor Corset Dress Worn Once", "price": 30, "shipping":5},
    {"title": "Windsor Satin Bodycon Dress", "price":27, "shipping":5},
    {"title": "Windsor Sequin Mini Dress", "price": 35, "shipping":6},
    {"title": "Windsor Hoco Dress Pink", "price": 27, "shipping":7},
]

#step 1: what each buyer paid in total (item + shipping)
total = []
for item in listings:
    total.append(item["price"] + item["shipping"])

#step 2: split the totals into quarters 
low, middle, high = statistics.quantiles(total, n=4)

#step 3: buyer pays shipping on top, so subtract it to get the price id list it at 
my_shipping = 7
quick_price = low - my_shipping
reccomended_price = middle - my_shipping
max_price = high - my_shipping

#step 4: what id keep on depop (3.3% + 0.45 on price+shipping)
def depop_take_home(price, shipping, boosted=False):
    fee = 0.033 * (price + shipping) + 0.45
    if boosted: 
            fee = fee + 0.12 * price
    return price - fee

# the fee amt is how much depop takes for payment processing fee (0.033 is 3.3%)
# 0.45 is flat 45 cent sale added to every sale 


print("Depop Quick Sale: $" + str(round(quick_price, 2)))
print("Depop Recommended Sale: $" + str(round(reccomended_price, 2)))
print("Depop Max Sale: $" + str(round(max_price, 2)))
print("You keep on Depop at the reccomended price: $" + str(round(depop_take_home(reccomended_price, my_shipping), 2)))

#str = string, $ + 7 is illegal, need $ + str(7) = $7 
#round(  2) rounds to 2 decimal places, so $7.00 instead of $7.0
# append adds to the end of a list 

#  DEPOP US FEES AS OF 2026!

my_old_price = 10
kept_then = depop_take_home(my_old_price, my_shipping)
kept_now=depop_take_home(reccomended_price, my_shipping)
print("My $10 sale kept:  $" + str(round(kept_then, 2)))
print("At the reccomended price: $" + str(round(kept_now,  2)))
print("Money left on the table $" + str(round(kept_now - kept_then,  2)))
print("$10 sale, not boosted: $" + str(round(depop_take_home(10, 7), 2)))
print("$10 sale, boosted: $" + str(round(depop_take_home(10, 7, True), 2)))

#step4b what id keep on vinted (0% payment processing fee, but 0.007 flat fee that the BUYER pays for)
def vinted_take_home(price, shipping, boosted=False): 
    fee = 0 * (price + shipping) #vinted does not charge sellers a fee 
    if boosted :
         fee = fee + 0.02 * price
    return price - fee
#vinted charges $0 in selling or listed fees. 

print("Vinted Quick Sale: $" + str(round(quick_price, 2)))
print("Vinted Recommended Sale: $" + str(round(reccomended_price, 2)))
print("Vinted Max Sale: $" + str(round(max_price, 2)))
print("You keep total on Vinted: $" + str(round(vinted_take_home(reccomended_price, my_shipping), 2)))


print("You keep on Depop:  $" + str(round(depop_take_home(reccomended_price, my_shipping), 2)))
print("You keep on Vinted: $" + str(round(vinted_take_home(reccomended_price, my_shipping), 2)))
print("My $10 Depop sale (boosted) kept: $" + str(round(depop_take_home(10, my_shipping, True), 2)))

import statistics
import streamlit as st
from pricer import depop_take_home, vinted_take_home


st.set_page_config(page_title="ThriftScout", layout="wide")
#sample listings data
listings = [
    {"brand": "Windsor", "style": "dress", "size": "S", "price": 25, "shipping":7},
    {"brand": "Windsor", "style": "Dress", "size": "S", "price": 30, "shipping": 5},
    {"brand": "Windsor", "style": "Dress", "size": "S", "price": 27, "shipping": 5},
    {"brand": "Windsor", "style": "Dress", "size": "S", "price": 22, "shipping": 7},
    {"brand": "Windsor", "style": "Dress", "size": "M", "price": 20, "shipping": 6},
    {"brand": "Nike", "style": "Hoodie", "size": "M", "price": 55, "shipping": 8},
    {"brand": "Nike", "style": "Hoodie", "size": "M", "price": 62, "shipping": 8},
    {"brand": "Nike", "style": "Hoodie", "size": "M", "price": 58, "shipping": 8},
    {"brand": "Hollister", "style": "Hoodie", "size": "S", "price": 15, "shipping": 6},
    {"brand": "Hollister", "style": "Hoodie", "size": "S", "price": 18, "shipping": 6},
    {"brand": "Hollister", "style": "Hoodie", "size": "S", "price": 16, "shipping": 6},
]

st.title("ThriftScout")
st.write("See what you'll actually keep before you list.")

#inputs
# ---------- Inputs ----------
st.subheader("Your item")
col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    brand = st.selectbox("Brand", ["Windsor", "Nike", "Hollister", "Adidas", "Skims", "American Eagle", "Pacsun", "Brandy Melville", "Pink", "Other"])
with col2:
    style = st.selectbox("Clothing style", ["Dress", "Hoodie", "T-shirt", "Jeans", "Skirt", "Shorts", "Jacket", "Other"])
with col3:
    size = st.selectbox("Size", ["XS", "S", "M", "L", "XL"])
with col4:
    color = st.selectbox("Color", ["Black", "White", "Red", "Blue", "Green", "Pink", "Yellow", "Purple", "Other"])
with col5:
    condition = st.selectbox("Condition", ["New with tags", "New without tags", "Like new", "Gently used", "Used"])

col6, col7, col8 = st.columns(3)
with col6:
    paid = st.number_input("You paid ($)", min_value=0.0, value=60.0)
with col7:
    my_price = st.number_input("Price you plan to list ($)", min_value=0.0, value=10.0)
with col8:
    shipping = st.number_input("Buyer pays shipping ($)", min_value=0.0, value=7.0)

boosted = st.checkbox("Boost on Depop")

st.divider()

# ---------- Depop vs Vinted at YOUR price (always shows) ----------
st.subheader("Depop vs Vinted at your price")

keep_depop = depop_take_home(my_price, shipping, boosted)
keep_vinted = vinted_take_home(my_price, shipping)

d1, d2 = st.columns(2)
d1.metric("Depop", "$" + str(round(keep_depop, 2)),
          delta=str(round(keep_depop - paid, 2)) + " vs. what you paid")
d2.metric("Vinted", "$" + str(round(keep_vinted, 2)),
          delta=str(round(keep_vinted - paid, 2)) + " vs. what you paid")

# Which app is better?
difference = abs(keep_depop - keep_vinted)
if keep_vinted > keep_depop:
    st.success("Vinted is better: you'd keep $" + str(round(difference, 2)) + " more than on Depop.")
elif keep_depop > keep_vinted:
    st.success("Depop is better: you'd keep $" + str(round(difference, 2)) + " more than on Vinted.")
else:
    st.info("Both apps leave you the same amount.")

# Warn if you'd lose money either way
best = max(keep_depop, keep_vinted)
if best < paid:
    st.warning("Either way, you'd keep $" + str(round(paid - best, 2)) + " less than you paid.")

st.divider()

# ---------- Market check (only when there are similar listings) ----------
st.subheader("Market check")

matches = []
for item in listings:
    if item["brand"] == brand and item["style"] == style and item["size"] == size:
        matches.append(item["price"] + item["shipping"])

if len(matches) < 3:
    st.info("No similar listings for this brand, style, and size yet, so there's no market price to compare.")
else:
    low, middle, high = statistics.quantiles(matches, n=4)
    quick = low - shipping
    recommended = middle - shipping
    top = high - shipping

    st.caption("Based on " + str(len(matches)) + " similar listings")
    c1, c2, c3 = st.columns(3)
    c1.metric("Quick sale", "$" + str(round(quick)))
    c2.metric("Recommended", "$" + str(round(recommended)))
    c3.metric("Max", "$" + str(round(top)))

    if my_price < quick:
        st.error("$" + str(round(my_price)) + " is below what similar items sell for. Try about $" + str(round(recommended)) + ".")
    elif my_price > top:
        st.warning("$" + str(round(my_price)) + " is above what similar items sell for, so it may sit unsold.")
    else:
        st.success("$" + str(round(my_price)) + " is within the market range.")

from urllib.parse import quote_plus

st.divider()
st.subheader("See similar listings")

search = brand + " " + style + " size " + size
st.write("Searching for: **" + search + "**")

b1, b2 = st.columns(2)
b1.link_button("Search on Depop", "https://www.depop.com/search/?q=" + quote_plus(search))
b2.link_button("Search on Vinted", "https://www.vinted.com/catalog?search_text=" + quote_plus(search))
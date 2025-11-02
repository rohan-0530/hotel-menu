import streamlit as st

menu = {
    'chicken biryani': 180,
    'parota': 25,
    'paneer curry': 95,
    'ice cream': 100,
    'choclate': 60,
}

st.title("🍽️ Munjagalla's Restaurant")
st.write("### Menu")
for item, price in menu.items():
    st.write(f"{item} : Rs{price}")

order_total = 0
selected_items = st.multiselect("Select items to order:", menu.keys())

if st.button("Place Order"):
    order_total = sum(menu[item] for item in selected_items)
    st.success(f"Your total bill is Rs {order_total}")
    st.balloons()

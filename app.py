import streamlit as st
import pandas as pd

# Load or initialize sales data
if "sales" not in st.session_state:
    st.session_state.sales = pd.DataFrame(columns=["Customer", "Product", "Quantity", "Price", "Total"])

st.title("🛒 Shop Sale & Purchase App")

# Input form
with st.form("sales_form"):
    customer = st.text_input("Customer Name")
    product = st.text_input("Product Name")
    qty = st.number_input("Quantity", min_value=1, step=1)
    price = st.number_input("Price per item", min_value=1.0, step=0.5)
    submitted = st.form_submit_button("Add Sale")

    if submitted:
        total = qty * price
        new_row = {"Customer": customer, "Product": product, "Quantity": qty, "Price": price, "Total": total}
        st.session_state.sales = pd.concat([st.session_state.sales, pd.DataFrame([new_row])], ignore_index=True)
        st.success(f"Added: {product} x {qty} for {customer}")

# Display sales
st.subheader("Sales Records")
st.dataframe(st.session_state.sales)

# Download as Excel
st.download_button(
    "Download Sales Data",
    st.session_state.sales.to_csv(index=False).encode("utf-8"),
    "sales.csv",
    "text/csv"
)


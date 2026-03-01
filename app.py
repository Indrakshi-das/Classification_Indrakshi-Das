import streamlit as st
import pandas as pd
from sklearn.linear_model import LogisticRegression

st.set_page_config(page_title="Delivery Delay Checker", layout="centered")
st.title("Delivery Delay Prediction")

st.markdown("Enter order details to check delivery delay status")

# -------- User Inputs (Minimal) --------
ordered_qty = st.selectbox("Ordered Quantity", [0, 50, 100, 150, 200])
delivered_qty = st.selectbox("Delivered Quantity", [0, 50, 100, 150, 200])
inventory_qty = st.selectbox("Inventory Stock Quantity", [0, 50, 100, 150, 200])
planned_lead_time = st.selectbox("Planned Lead Time (Days)", [3, 5, 7, 10, 14])
actual_lead_time = st.selectbox("Actual Lead Time (Days)", [3, 5, 7, 10, 14])

# -------- Logic --------
if st.button("Check Delay Status"):
    delay = actual_lead_time - planned_lead_time

    if delay > 0:
        st.error(f" Delayed Delivery ({delay} days delay)")
    else:
        st.success(" On-Time Delivery")
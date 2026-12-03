
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="ShopLane Data Dashboard",
    page_icon="🛍️",
    layout="wide"
)

# Load data
df = pd.read_csv("data/clean/orders_clean.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

st.title("ShopLane Data Quality & Insights Dashboard")
st.write("Explore Pakistani online store order data.")

# Sidebar filters
st.sidebar.header("Filters")

cities = ["All"] + sorted(df["city"].dropna().unique().tolist())
selected_city = st.sidebar.selectbox("Select City", cities)

categories = ["All"] + sorted(df["category"].dropna().unique().tolist())
selected_category = st.sidebar.selectbox(
    "Select Category", categories
)

filtered_df = df.copy()

if selected_city != "All":
    filtered_df = filtered_df[
        filtered_df["city"] == selected_city
    ]

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["category"] == selected_category
    ]

# Metrics
st.subheader("Key Statistics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Orders", len(filtered_df))
col2.metric("Total Revenue (PKR)", 
            f"{(filtered_df['quantity'] * filtered_df['unit_price']).sum():,.0f}")
col3.metric("Returned Orders", 
            int(filtered_df["is_returned"].sum()))

# Charts
st.subheader("Data Insights")

chart1, chart2 = st.columns(2)

with chart1:
    st.write("Orders by City")
    city_data = filtered_df["city"].value_counts()
    st.bar_chart(city_data)

with chart2:
    st.write("Orders by Category")
    category_data = filtered_df["category"].value_counts()
    st.bar_chart(category_data)

st.write("Payment Methods")
payment_data = filtered_df["payment"].value_counts()
st.bar_chart(payment_data)

# Data table
st.subheader("Filtered Orders")
st.dataframe(filtered_df, width="stretch")

# Data quality
st.subheader("Data Quality Summary")
st.write("Missing values in filtered data:")
st.dataframe(
    filtered_df.isnull().sum().rename("Missing Values")
)

st.success("Dashboard loaded successfully!")

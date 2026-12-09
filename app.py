import streamlit as st
import pandas as pd

st.set_page_config(page_title="KPI Dashboard", layout="wide")
st.title("Store KPI Dashboard")

@st.cache_data
def load_data():
    df = pd.read_csv("data.csv", parse_dates=["date"])
    return df

df = load_data()

# --- Filter ---
regions = ["All"] + sorted(df["region"].unique())
selected_region = st.selectbox("Region", regions)

if selected_region == "All":
    filtered = df
else:
    filtered = df[df["region"] == selected_region]

# --- KPIs for yesterday ---
yesterday = df["date"].max()
df_yesterday = filtered[filtered["date"] == yesterday]

total_revenue = df_yesterday["revenue"].sum()
num_orders = df_yesterday["order_id"].nunique()
avg_order_value = total_revenue / num_orders if num_orders > 0 else 0

st.subheader(f"Yesterday ({yesterday:%d.%m.%Y})")
col1, col2, col3 = st.columns(3)
col1.metric("Total revenue", f"€{total_revenue:,.2f}")
col2.metric("Orders", num_orders)
col3.metric("Average order value", f"€{avg_order_value:,.2f}")

import streamlit as st
import pandas as pd

st.set_page_config(page_title="KPI Dashboard", layout="wide")
st.title("Store KPI Dashboard")

@st.cache_data
def load_data():
    df = pd.read_csv("data.csv", parse_dates=["date"])
    return df

df = load_data()

st.dataframe(df.head(10))

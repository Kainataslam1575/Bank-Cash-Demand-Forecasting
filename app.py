
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Bank Cash Demand Forecasting",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Bank Branch Cash Demand Forecasting")
st.subheader("Forecasting and Optimization System")

st.write(
    "Welcome to the Bank Cash Demand Forecasting "
    "and Optimization Application."
)

st.info("Your bank cash forecasting project is starting!")

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Select Page",
    ["Home", "Dataset", "Forecasting", "Optimization"]
)

if page == "Home":
    st.header("Project Dashboard")
    st.write("Predict future bank branch cash requirements.")

elif page == "Dataset":
    st.header("Upload Bank Dataset")
    file = st.file_uploader("Upload CSV file", type=["csv"])

    if file:
        df = pd.read_csv(file)
        st.dataframe(df)

elif page == "Forecasting":
    st.header("Cash Demand Forecasting")
    st.write("ML forecasting module will be added here.")

elif page == "Optimization":
    st.header("Cash Optimization")
    st.write("Cash optimization module will be added here.")

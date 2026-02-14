import streamlit as st
import pandas as pd
import plotly.express as px

# Load data
df = pd.read_csv("clean_snacks.csv")

st.sidebar.title("Filters")

categories = df["high_level_category"].unique()
selected_category = st.sidebar.multiselect(
    "Select Category",
    categories,
    default=None
)

filtered_df = df[df["high_level_category"].isin(selected_category)]


fig = px.scatter(
    filtered_df,
    x="sugars_100g",
    y="proteins_100g",
    color="high_level_category",
    hover_data=["product_name"],
    title="Sugar vs Protein by Category"
)

st.plotly_chart(fig, use_container_width=True)


HIGH_PROTEIN = 10   # grams
LOW_SUGAR = 5       # grams

fig.add_shape(
    type="rect",
    x0=0, x1=LOW_SUGAR,
    y0=HIGH_PROTEIN, y1=df["proteins_100g"].max(),
    line=dict(color="Red"),
    fillcolor="rgba(255,0,0,0.1)"
)


import streamlit as st
import pandas as pd
import plotly.express as px
import kagglehub

st.set_page_config(page_title="Netflix Dashboard", layout="wide")

st.title("🎬 Netflix Data Analytics Dashboard")

# Download dataset from KaggleHub
path = kagglehub.dataset_download("shivamb/netflix-shows")

df = pd.read_csv(path + "/netflix_titles.csv")

st.write("### Dataset Preview")
st.dataframe(df.head())

# Sidebar filters
st.sidebar.header("Filters")

type_filter = st.sidebar.multiselect(
    "Select Type",
    options=df["type"].dropna().unique(),
    default=df["type"].dropna().unique()
)

country_filter = st.sidebar.multiselect(
    "Select Country",
    options=df["country"].dropna().unique(),
)

filtered_df = df[df["type"].isin(type_filter)]

if country_filter:
    filtered_df = filtered_df[filtered_df["country"].isin(country_filter)]

# Movies vs TV Shows
st.subheader("Movies vs TV Shows")

type_count = filtered_df["type"].value_counts().reset_index()
type_count.columns = ["Type", "Count"]

fig1 = px.pie(type_count, names="Type", values="Count", title="Content Type Distribution")
st.plotly_chart(fig1, width="stretch")

# Content by Year
st.subheader("Content Added Over Years")

year_data = filtered_df["release_year"].value_counts().reset_index()
year_data.columns = ["Year", "Count"]

fig2 = px.line(year_data, x="Year", y="Count", title="Content Released Per Year")
st.plotly_chart(fig2, width="stretch")

# Top Countries
st.subheader("Top Countries")

country_data = filtered_df["country"].value_counts().head(10).reset_index()
country_data.columns = ["Country", "Count"]

fig3 = px.bar(country_data, x="Country", y="Count", title="Top 10 Countries")
st.plotly_chart(fig3, width="stretch")

# Genre analysis
st.subheader("Top Genres")

genre = df["listed_in"].str.split(",", expand=True).stack()

top_genres = genre.value_counts().head(10)

fig4 = px.bar(
    x=top_genres.values,
    y=top_genres.index,
    orientation="h"
)

st.plotly_chart(fig4, width="stretch")

# Search system
st.subheader("Search Netflix Titles")

search = st.text_input("Enter movie or show name")

if search:
    result = filtered_df[filtered_df["title"].str.contains(search, case=False, na=False)]
    st.dataframe(result)
    
    
    
    
    #py -m streamlit run Netflix_dashboard.py
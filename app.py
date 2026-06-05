import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Netflix Data Storytelling App")

# Load Dataset
df = pd.read_csv("netflix_titles.csv")

# Data Cleaning
df = df.drop_duplicates()

st.header("Dataset Introduction")

st.write("""
This dataset contains information about movies and TV shows available on Netflix.
The analysis helps us understand content trends, countries producing content,
ratings, and how Netflix has grown over the years.
""")

st.header("Dataset Overview")

st.write("Rows:", df.shape[0])
st.write("Columns:", df.shape[1])

st.dataframe(df.head())

# EDA Section
st.header("Exploratory Data Analysis")

# Chart 1
type_count = df["type"].value_counts().reset_index()
type_count.columns = ["Type of content", "Count"]

fig1 = px.bar(
    type_count,
    x="Type of content",
    y="Count",
    title="Movies vs TV Shows"
)

st.plotly_chart(fig1)

# Chart 2
df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")
df["year_added"] = df["date_added"].dt.year

year_count = df["year_added"].value_counts().sort_index().reset_index()
year_count.columns = ["Year", "Count"]

fig2 = px.line(
    year_count,
    x="Year",
    y="Count",
    title="Content Added Over Time"
)

st.plotly_chart(fig2)

# Chart 3
country_count = (
    df["country"]
    .dropna()
    .value_counts()
    .head(10)
    .reset_index()
)

country_count.columns = ["Country", "Count"]

fig3 = px.bar(
    country_count,
    x="Country",
    y="Count",
    title="Top Countries Producing Content"
)

st.plotly_chart(fig3)

# Insights
st.header("Insights and Findings")

st.write("""
1. Movies are more common than TV Shows on Netflix.

2. Netflix content increased significantly after 2015.

3. The United States contributes the highest number of titles.

4. Content is available from many countries around the world.

5. Netflix has expanded rapidly over the years.
""")

# Conclusion
st.header("Conclusion")

st.write("""
Netflix has grown into a global entertainment platform with a large collection
of movies and TV shows. The analysis shows a steady increase in content and
strong participation from multiple countries.
""")
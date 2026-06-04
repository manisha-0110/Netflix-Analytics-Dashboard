import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Netflix Analytics Dashboard",
    page_icon="🎬",
    layout="wide"
)
st.markdown("""
<style>

.stApp {
    background-color: #141414;
}

h1 {
    color: #E50914 !important;
    font-weight: 800;
}

div[data-testid="metric-container"] {
    background: linear-gradient(145deg, #1f1f1f, #2a2a2a);
    border: 1px solid #E50914;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 0px 12px rgba(229,9,20,0.4);
}

</style>
""", unsafe_allow_html=True)
df = pd.read_csv("netflix_titles.csv") 
# SIDEBAR
st.sidebar.title("Filters")
 
st.sidebar.image(
    "https://upload.wikimedia.org/wikipedia/commons/0/08/Netflix_2015_logo.svg",
    width=180
)

selected_type = st.sidebar.selectbox(
    "Select Content Type",
    ["All", "Movie", "TV Show"]
)
country = st.sidebar.selectbox(
    "Select Country",
    ["All"] + sorted(df["country"].dropna().unique().tolist())
)
 
# FILTER LOGIC
if selected_type != "All":
    filtered_df = df[df["type"] == selected_type]
else:
    filtered_df = df

if country != "All":
    filtered_df = filtered_df[
        filtered_df["country"] == country
    ]

# YEAR SLIDER ← PASTE HERE
year = st.sidebar.slider(
    "Release Year",
    int(df["release_year"].min()),
    int(df["release_year"].max()),
    int(df["release_year"].max())
)

filtered_df = filtered_df[
    filtered_df["release_year"] <= year
]

# KPI CARDS
total_titles = len(filtered_df)
total_movies = len(filtered_df[filtered_df['type']=="Movie"])
total_tvshows = len(filtered_df[filtered_df['type']=="TV Show"])
total_countries = filtered_df['country'].nunique()

st.markdown(
    "<h1 style='color:#E50914;'>🎬 Netflix Analytics Dashboard</h1>",
    unsafe_allow_html=True
)

st.caption(
    "Interactive dashboard built using Python, Pandas, Plotly and Streamlit"
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("🎬 Total Titles", total_titles)
col2.metric("🎥 Movies", total_movies)
col3.metric("📺 TV Shows", total_tvshows)
col4.metric("🌍 Countries", total_countries)
 

# CONTENT GROWTH CHART
year_count = filtered_df['release_year'].value_counts().sort_index()

fig = px.line(
    x=year_count.index,
    y=year_count.values,
    title="📈 Netflix Content Growth Over Years",
    markers=True
)

fig.update_traces(
    hovertemplate=
    "Year: %{x}<br>Titles: %{y}<extra></extra>"
)

fig.update_layout(
    template="plotly_dark"
) 
# ==============================
# COUNTRIES CHART
# ==============================

country_count = (
    filtered_df['country']
    .dropna()
    .value_counts()
    .head(10)
)

fig2 = px.bar(
    x=country_count.values,
    y=country_count.index,
    orientation='h',
    title="Top Countries on Netflix",
    color=country_count.values,
    color_continuous_scale="Reds"
)

fig2.update_layout(template="plotly_dark")
fig2.update_coloraxes(showscale=False)
# ==============================
# GENRES CHART
# ==============================

genre_count = (
    filtered_df['listed_in']
    .value_counts()
    .head(10)
)

fig3 = px.bar(
    x=genre_count.values,
    y=genre_count.index,
    orientation='h',
    title="Top Genres on Netflix",
    color=genre_count.values,
    color_continuous_scale="Reds"
)

fig3.update_layout(template="plotly_dark")
fig3.update_coloraxes(showscale=False)

# ==============================
# DIRECTORS CHART
# ==============================

director_count = (
    filtered_df['director']
    .dropna()
    .value_counts()
    .head(10)
)

fig4 = px.bar(
    x=director_count.values,
    y=director_count.index,
    orientation='h',
    title="Top Directors on Netflix",
    color=director_count.values,
    color_continuous_scale="Reds"
)

fig4.update_layout(template="plotly_dark")
fig4.update_coloraxes(showscale=False)

# ==============================
# RATINGS CHART
# ==============================

rating_count = (
    filtered_df['rating']
    .value_counts()
    .head(10)
)

fig5 = px.bar(
    x=rating_count.index,
    y=rating_count.values,
    title="Netflix Ratings",
    color=rating_count.values,
    color_continuous_scale="Reds"
)

fig5.update_layout(template="plotly_dark")
fig5.update_coloraxes(showscale=False)

# ==============================
# SIDE BY SIDE CHARTS
# ==============================

col_left, col_right = st.columns(2)

with col_left:
    st.subheader("🌍 Top 10 Countries")
    st.plotly_chart(
        fig2,
        use_container_width=True,
        key="countries_chart"
    )

with col_right:
    st.subheader("🎭 Top 10 Genres")
    st.plotly_chart(
        fig3,
        use_container_width=True,
        key="genres_chart"
    )

col_left2, col_right2 = st.columns(2)

with col_left2:
    st.subheader("🎬 Top Directors")
    st.plotly_chart(
        fig4,
        use_container_width=True,
        key="directors_chart"
    )

with col_right2:
    st.subheader("⭐ Ratings Distribution")
    st.plotly_chart(
        fig5,
        use_container_width=True,
        key="ratings_chart"
    ) 
# PIE CHART

st.subheader("🥧 Movies vs TV Shows")

type_count = filtered_df["type"].value_counts()

fig6 = px.pie(
    values=type_count.values,
    names=type_count.index,
    title="Movies vs TV Shows",
    color=type_count.index,
    color_discrete_map={
        "Movie": "#E50914",
        "TV Show": "#B81D24"
    }
)
fig6.update_layout(
    template="plotly_dark",
    height=500
)

st.plotly_chart(
    fig6,
    use_container_width=True,
    key="pie_chart"
)
st.download_button(
    label="📥 Download Filtered Data",
    data=filtered_df.to_csv(index=False),
    file_name="netflix_filtered_data.csv",
    mime="text/csv"
)
st.markdown("---")

st.caption(
    "Netflix Analytics Dashboard | Built with Python, Pandas, Plotly & Streamlit"
)
st.markdown("## 📌 Dashboard Insights")

st.markdown(f"""
<div style="
background-color:#2b0a0a;
padding:20px;
border-radius:10px;
border-left:5px solid #E50914;
">
<h4>📺 Total Content: {total_titles}</h4>
<h4>🌎 Countries: {total_countries}</h4>
<h4>🎬 Movies: {total_movies}</h4>
<h4>📺 TV Shows: {total_tvshows}</h4>
</div>
""", unsafe_allow_html=True)

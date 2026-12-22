import streamlit as st

from app_model.db import connect_database
from app_model.records import count_records, get_all_records, get_columns, search_records
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("Data")
st.title("Explore Travel Packages")
st.write("Browse available travel packages and explore destinations based on your preferences.")
st.write("Use the search, filters and sorting options to find packages that suit your interests and budget.")

conn = connect_database()

try:
    df = get_all_records(conn)
except Exception:          # the records table does not exist yet
    st.info("The database has no data yet. Run `python load_data.py` in the terminal first.")
    st.stop()

# search
left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Contains")
if search_text:
    df = search_records(conn, search_column, search_text)

# travel filters
country = st.selectbox("Country", ["All"] + sorted(df["Country"].dropna().unique().tolist()))
travel_type = st.selectbox("Travel Type", ["All"] + sorted(df["Travel_Type"].dropna().unique().tolist()))
season = st.selectbox("Best Season", ["All"] + sorted(df["Best_Season"].dropna().unique().tolist()))
hotel_stars = st.selectbox("Hotel Stars", ["All"] + sorted(df["Hotel_Stars"].dropna().unique().tolist()))

if country != "All":
    df = df[df["Country"] == country]

if travel_type != "All":
    df = df[df["Travel_Type"] == travel_type]

if season != "All":
    df = df[df["Best_Season"] == season]

if hotel_stars != "All":
    df = df[df["Hotel_Stars"] == hotel_stars]

# travel budget
if not df.empty:
    low, high = float(df["Total_Cost_AED"].min()), float(df["Total_Cost_AED"].max())

    if low < high:
        chosen = st.slider("Travel Budget (AED)", low, high, (low, high))
        df = df[df["Total_Cost_AED"].between(*chosen)]

# sort
sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value=True)
df = df.sort_values(sort_column, ascending=not largest_first)

st.caption(f"Showing {len(df)} of {count_records(conn)} rows")
st.dataframe(df, hide_index=True)
conn.close()
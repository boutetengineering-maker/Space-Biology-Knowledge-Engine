import pandas as pd

DATA_URL = "https://raw.githubusercontent.com/jgalazka/SB_publications/main/SB_publications.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_URL)
    return df

def search_publications(query):
    df = load_data()
    filtered = df[df["summary"].str.contains(query, case=False, na=False)]
    return filtered[["title", "year", "platform", "organism", "url"]].head(10)

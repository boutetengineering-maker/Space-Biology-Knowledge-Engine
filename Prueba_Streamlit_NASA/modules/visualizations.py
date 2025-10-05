import streamlit as st
import plotly.express as px
import pandas as pd

DATA_URL = "https://raw.githubusercontent.com/jgalazka/SB_publications/main/SB_publications.csv"

@st.cache_data
def load_data():
    return pd.read_csv(DATA_URL)

def show_overview():
    st.markdown("### Overview of NASA Bioscience Publications")
    df = load_data()

    # Publications over time
    yearly = df.groupby("year").size().reset_index(name="Publications")
    fig1 = px.line(yearly, x="year", y="Publications", title="Publications Over Years")
    st.plotly_chart(fig1, use_container_width=True)

    # Publications per platform
    if "platform" in df.columns:
        plat = df.groupby("platform").size().reset_index(name="Publications")
        fig2 = px.bar(plat, x="platform", y="Publications", title="Publications per Platform")
        st.plotly_chart(fig2, use_container_width=True)

    # Publications by organism
    if "organism" in df.columns:
        org = df.groupby("organism").size().reset_index(name="Publications")
        fig3 = px.pie(org, names="organism", values="Publications", title="Organism Distribution")
        st.plotly_chart(fig3, use_container_width=True)

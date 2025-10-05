import streamlit as st
import plotly.express as px
import pandas as pd

def show_overview():
    st.markdown("### Overview of NASA Bioscience Publications")
    data = pd.DataFrame({
        "Year": [2018, 2019, 2020, 2021, 2022],
        "Publications": [50, 80, 100, 150, 200]
    })
    fig = px.bar(data, x="Year", y="Publications", title="Publications over Years")
    st.plotly_chart(fig)

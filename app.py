import streamlit as st
import pandas as pd
import plotly.express as px
import folium
from streamlit_folium import st_folium
import json

st.set_page_config(layout="wide")

st.title("📊 Penyebaran HIV di Kota Bogor")

# LOAD DATA
df = pd.read_excel('/content/drive/MyDrive/Data_Hiv/data_hiv.xlsx')

# GRAFIK
st.subheader("📈 Grafik Kasus HIV")
fig = px.line(df, x='tahun', y='kasus')
st.plotly_chart(fig, use_container_width=True)

# LOAD PETA
st.subheader("🗺️ Peta Penyebaran")
with open('/content/drive/MyDrive/Data_Hiv/peta_bogor.geojson') as f:
    geojson_data = json.load(f)

m = folium.Map(location=[-6.6, 106.8], zoom_start=12)

folium.Choropleth(
    geo_data=geojson_data,
    data=df,
    columns=['kecamatan', 'kasus'],
    key_on='feature.properties.kecamatan',
    fill_color='Reds',
    legend_name='Kasus HIV'
).add_to(m)

st_folium(m, width=700)

# ANALISIS
st.subheader("📊 Insight")
st.write("Total kasus:", df['kasus'].sum())
st.write("Wilayah tertinggi:", df.loc[df['kasus'].idxmax()]['kecamatan'])

# TENTANG
st.subheader("🧬 Tentang HIV")
st.write("HIV adalah virus yang menyerang sistem kekebalan tubuh manusia.")
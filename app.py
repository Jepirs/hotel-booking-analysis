import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Analisis Hotel Booking", layout="wide")
st.title("Analisis Data Hotel Booking Demand")
st.write("Nama: Jeffrey Leonardo Wijaya")

@st.cache_data
def load_data():
    df = pd.read_csv("hotel_bookings.csv")
    df = df.drop_duplicates()
    df["children"] = df["children"].fillna(0)
    df["country"] = df["country"].fillna("Unknown")
    return df

df = load_data()

# Ringkasan
col1, col2, col3 = st.columns(3)
col1.metric("Total Booking", f"{len(df):,}")
col2.metric("Tingkat Pembatalan", f"{df['is_canceled'].mean()*100:.1f}%")
col3.metric("Jumlah Jenis Hotel", df["hotel"].nunique())

# Pertanyaan 1
st.subheader("Pertanyaan 1: Jenis hotel mana yang paling banyak dibatalkan?")
fig1, ax1 = plt.subplots(figsize=(6, 4))
sns.countplot(data=df, x="hotel", hue="is_canceled", ax=ax1)
ax1.set_title("Pembatalan per Jenis Hotel")
col, _ = st.columns([2, 1])
with col:
    st.pyplot(fig1)

# Pertanyaan 2
st.subheader("Pertanyaan 2: Bulan apa yang paling banyak terjadi booking?")
urutan = ["January","February","March","April","May","June","July",
          "August","September","October","November","December"]
fig2, ax2 = plt.subplots(figsize=(6, 4))
df["arrival_date_month"].value_counts().reindex(urutan).plot(kind="bar", ax=ax2)
ax2.set_title("Jumlah Booking per Bulan")
col, _ = st.columns([2, 1])
with col:
    st.pyplot(fig2)
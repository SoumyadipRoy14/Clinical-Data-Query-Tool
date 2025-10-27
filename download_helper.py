# download_helper.py
import streamlit as st
import pandas as pd

def download_csv(df, filename):
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label=f"⬇ Download {filename}",
        data=csv,
        file_name=filename,
        mime="text/csv"
    )

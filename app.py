import streamlit as st
import pandas as pd
import sqlite3
from queries import QUERIES
from download_helper import download_csv

DB_PATH = "SR_database.db"

st.set_page_config(page_title="Multi-Query Export Tool", layout="wide")

# Custom CSS for attractive UI

st.markdown("""
    <style>
        body {
            background: linear-gradient(135deg, #e0eafc 0%, #cfdef3 100%);
        }
        .color-bar {
            height: 40px;
            border-radius: 12px;
            margin-bottom: 0.5em;
        }
        .card {
            background: transparent;
            border-radius: 12px;
            box-shadow: none;
            padding: 1em;           /* Reduced from 2em */
            margin-bottom: 0.5em;   /* Reduced from 2em */
        }
        h1, h3 {
            font-family: 'Segoe UI', sans-serif;
        }
        .section-label {
            color: #23272f;
            font-size: 1.3em;
            font-weight: 600;
            margin-bottom: 1em;
            margin-top: 0.2em;
            letter-spacing: 1px;
        }
    </style>
""", unsafe_allow_html=True)


st.markdown(
    """
    <h1 style='text-align: center; color: #4CAF50; margin-bottom:0;'>📊 Multi-Query Export Tool</h1>
    <p style='text-align: center; color: #FF9800; font-size:1.2em;'>Select a dataset and download instantly</p>
    """,
    unsafe_allow_html=True
)

def run_query(sql):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(sql, conn)
    conn.close()
    return df

colors = ["#4CAF50", "#2196F3", "#9C27B0", "#FF5722", "#009688"]

# Track which button was clicked
if "active_report" not in st.session_state:
    st.session_state["active_report"] = None

left, right = st.columns([1, 3])

with left:
    st.markdown("### Select Dataset")
    for i, label in enumerate(QUERIES.keys()):
        if st.button(label, key=f"btn_{label}"):
            # Toggle: close if same button clicked again
            if st.session_state["active_report"] == label:
                st.session_state["active_report"] = None
            else:
                st.session_state["active_report"] = label

with right:
    if st.session_state["active_report"]:
        label = st.session_state["active_report"]
        query = QUERIES[label]
        color = colors[list(QUERIES.keys()).index(label)]
        st.markdown(f"<div class='color-bar' style='background-color:{color};'></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='section-label'>{label}</div>", unsafe_allow_html=True)
        try:
            df = run_query(query)
            if df.empty:
                st.warning("No data found.")
            else:
                st.dataframe(df.head(5), use_container_width=True)
                download_csv(df, f"{label}.csv")
        except Exception as e:
            st.error(f"Error: {e}")
    st.markdown("</div>", unsafe_allow_html=True)
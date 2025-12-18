import streamlit as st
from pathlib import Path
from io import StringIO
import csv
import json

from csv_profiler.profiling import profile_rows
from csv_profiler.render import render_markdown



# t1
st.set_page_config(page_title="CSV Profiler", layout="wide")
st.title("CSV Profiler")
st.caption("Week 01 - Day 04: Streamlit GUI")
st.sidebar.header("Input")
#extra for style  from Excersise
source =st.sidebar.selectbox("Data source", ['Upload','Local path'])

st.write(source)

rows_placeholder = st.empty()
report_placeholder = st.empty()

# t2: 
uploaded = st.file_uploader("Upload a CSV", type=['csv'])

rows = []
if uploaded:
    text = uploaded.getvalue().decode("utf-8-sig")
    file_like = StringIO(text)
    reader = csv.DictReader(file_like)
    rows = list(reader)

    show = st.checkbox("Show preview")
    if show:
        st.write("Rows:", len(rows))
        st.write(rows[:3])  


# t6
if uploaded:
    if len(rows) == 0:
        st.error("No content in CSV")
        st.stop()
    if len(rows[0]) == 0:
        st.warning("No headers detected")


# t3:
if rows:
    if st.button("Generate report"):
        report = profile_rows(rows)
        st.session_state['report'] = report

        
        cols = st.columns(2)
        cols[0].metric("Rows", report["n_rows"])
        cols[1].metric("Columns", report["n_cols"])


# t4:
if "report" in st.session_state:
    report = st.session_state['report']

    r_name = st.text_input("Report Name", value="report")

    st.subheader("Column Profiles")
    st.table(report['columns'])

    with st.expander("Markdown Preview"):
        st.markdown(render_markdown(report))


# t5: 
    st.subheader("Download")

    st.download_button(
        "Download JSON",
        data=json.dumps(report, indent=2),
        file_name=f"{r_name}.json",
        
    )

    st.download_button(
        "Download Markdown",
        data=render_markdown(report),
        file_name=f"{r_name}.md",
        
    )











import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page configuration
st.set_page_config(
    page_title="HR Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load dataset
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "employee_data.csv"

df = pd.read_csv(DATA_PATH)
# Dashboard title
st.title("Employee Attrition Analysis Dashboard")
st.write("An interactive HR Analytics project using Python.")

# Calculate metrics
total_employees = len(df)
employees_left = (df["Attrition"] == "Yes").sum()
attrition_rate = (employees_left / total_employees) * 100

# Display metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Employees", total_employees)
col2.metric("Employees Left", employees_left)
col3.metric("Attrition Rate", f"{attrition_rate:.2f}%")

# Department filter
st.subheader("Department Analysis")

department = st.selectbox(
    "Select Department",
    ["All"] + sorted(df["Department"].unique().tolist())
)

if department != "All":
    filtered_df = df[df["Department"] == department]
else:
    filtered_df = df

# Attrition chart
fig, ax = plt.subplots(figsize=(8, 5))

sns.countplot(
    data=filtered_df,
    x="Attrition",
    ax=ax
)

ax.set_title("Employee Attrition Distribution")

st.pyplot(fig)

# Overtime analysis
st.subheader("Overtime vs Attrition")

fig2, ax2 = plt.subplots(figsize=(8, 5))

sns.countplot(
    data=filtered_df,
    x="OverTime",
    hue="Attrition",
    ax=ax2
)

ax2.set_title("Overtime and Employee Attrition")

st.pyplot(fig2)

# Show dataset
st.subheader("Employee Dataset")
st.dataframe(filtered_df)

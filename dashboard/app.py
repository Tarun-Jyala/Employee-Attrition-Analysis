
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="HR Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = PROJECT_ROOT / "data" / "employee_data.csv"
MODEL_DIR = PROJECT_ROOT / "models"

# --------------------------------------------------
# LOAD DATASET AND MODELS
# --------------------------------------------------

df = pd.read_csv(DATA_PATH)

logistic_model = joblib.load(
    MODEL_DIR / "logistic_regression_model.pkl"
)

random_forest_model = joblib.load(
    MODEL_DIR / "random_forest_model.pkl"
)

# --------------------------------------------------
# DASHBOARD TITLE
# --------------------------------------------------

st.title("Employee Attrition Analysis Dashboard")

st.write(
    "An interactive HR Analytics and Machine Learning "
    "project using Python."
)

# ==================================================
# SECTION 1: HR ANALYTICS OVERVIEW
# ==================================================

st.header("HR Analytics Overview")

# Calculate metrics
total_employees = len(df)

employees_left = (df["Attrition"] == "Yes").sum()

attrition_rate = (employees_left / total_employees) * 100

# Display metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Employees", total_employees)

col2.metric("Employees Left", employees_left)

col3.metric("Attrition Rate", f"{attrition_rate:.2f}%")

# --------------------------------------------------
# DEPARTMENT FILTER
# --------------------------------------------------

st.subheader("Department Analysis")

department = st.selectbox(
    "Select Department",
    ["All"] + sorted(df["Department"].unique().tolist())
)

if department != "All":
    filtered_df = df[df["Department"] == department]
else:
    filtered_df = df

# --------------------------------------------------
# ATTRITION DISTRIBUTION
# --------------------------------------------------

st.subheader("Employee Attrition Distribution")

fig, ax = plt.subplots(figsize=(8, 5))

sns.countplot(
    data=filtered_df,
    x="Attrition",
    ax=ax
)

ax.set_title("Employee Attrition Distribution")
ax.set_xlabel("Attrition")
ax.set_ylabel("Number of Employees")

st.pyplot(fig)
plt.close(fig)

# --------------------------------------------------
# OVERTIME ANALYSIS
# --------------------------------------------------

st.subheader("Overtime vs Attrition")

fig2, ax2 = plt.subplots(figsize=(8, 5))

sns.countplot(
    data=filtered_df,
    x="OverTime",
    hue="Attrition",
    ax=ax2
)

ax2.set_title("Overtime and Employee Attrition")
ax2.set_xlabel("Overtime")
ax2.set_ylabel("Number of Employees")

st.pyplot(fig2)
plt.close(fig2)

# --------------------------------------------------
# EMPLOYEE DATASET
# --------------------------------------------------

st.subheader("Employee Dataset")

st.dataframe(filtered_df, width="stretch")

# ==================================================
# SECTION 2: EMPLOYEE ATTRITION PREDICTION
# ==================================================

st.divider()

st.header("Employee Attrition Prediction")

st.write(
    "Enter employee details below to estimate "
    "the likelihood of employee attrition."
)

# Features used during model training
excluded_columns = [
    "Attrition",
    "EmployeeNumber",
    "EmployeeCount",
    "Over18",
    "StandardHours"
]

feature_columns = [
    col for col in df.columns
    if col not in excluded_columns
]

# --------------------------------------------------
# EMPLOYEE INFORMATION FORM
# --------------------------------------------------

with st.form("prediction_form"):

    st.subheader("Employee Information")

    employee_data = {}

    col1, col2 = st.columns(2)

    for index, feature in enumerate(feature_columns):

        target_col = col1 if index % 2 == 0 else col2

        with target_col:

            # Numerical features
            if pd.api.types.is_numeric_dtype(df[feature]):

                minimum = int(df[feature].min())
                maximum = int(df[feature].max())
                default = int(df[feature].median())

                employee_data[feature] = st.number_input(
                    feature,
                    min_value=minimum,
                    max_value=maximum,
                    value=default,
                    step=1,
                    key=f"input_{feature}"
                )

            # Categorical features
            else:

                options = sorted(
                    df[feature].dropna().unique().tolist()
                )

                employee_data[feature] = st.selectbox(
                    feature,
                    options,
                    key=f"input_{feature}"
                )

    st.divider()

    # Select machine learning model
    model_choice = st.selectbox(
        "Choose Machine Learning Model",
        ["Logistic Regression", "Random Forest"]
    )

    predict_button = st.form_submit_button(
        "Predict Employee Attrition"
    )

# ==================================================
# SECTION 3: PREDICTION RESULT
# ==================================================

if predict_button:

    # Convert employee details into DataFrame
    input_df = pd.DataFrame(
        [employee_data],
        columns=feature_columns
    )

    # Select model
    if model_choice == "Logistic Regression":

        selected_model = logistic_model

    else:

        selected_model = random_forest_model

    # Generate prediction
    prediction = selected_model.predict(input_df)[0]

    # Calculate prediction probabilities
    probabilities = selected_model.predict_proba(input_df)[0]

    positive_index = list(
        selected_model.classes_
    ).index(1)

    attrition_probability = (
        probabilities[positive_index] * 100
    )

    # Display result
    st.divider()

    st.subheader("Prediction Result")

    if prediction == 1:

        st.error(
            "This employee is predicted to leave."
        )

    else:

        st.success(
            "This employee is predicted to stay."
        )

    # Display probability
    st.metric(
        "Estimated Attrition Probability",
        f"{attrition_probability:.2f}%"
    )

    st.progress(
        int(round(attrition_probability))
    )

    st.write("Selected Model:", model_choice)

    st.caption(
        "This prediction is a machine learning estimate, "
        "not a certainty. It should not be used as the "
        "sole basis for HR decisions."
    )


# ==================================================
# SECTION 4: FEATURE IMPORTANCE ANALYSIS
# ==================================================

st.divider()

st.header("Feature Importance Analysis")

st.write(
    "The following chart shows the top 10 features "
    "used by the Random Forest model."
)

# Get trained Random Forest classifier
rf_classifier = random_forest_model.named_steps["classifier"]

# Get feature names after preprocessing
feature_names = (
    random_forest_model
    .named_steps["preprocessor"]
    .get_feature_names_out()
)

# Create feature importance dataframe
importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": rf_classifier.feature_importances_
})

# Select top 10 features
importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
).head(10)

# Create chart
fig3, ax3 = plt.subplots(figsize=(10, 6))

sns.barplot(
    data=importance_df.sort_values("Importance"),
    x="Importance",
    y="Feature",
    ax=ax3
)

ax3.set_title("Top 10 Employee Attrition Factors")
ax3.set_xlabel("Feature Importance")
ax3.set_ylabel("Features")

st.pyplot(fig3)
plt.close(fig3)

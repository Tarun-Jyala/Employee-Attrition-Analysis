# Employee Attrition Analysis

An end-to-end HR analytics project using Python to explore employee attrition patterns, identify potential factors associated with employees leaving an organization, and present insights through an interactive Streamlit dashboard.

## Project Overview

Employee attrition is an important challenge for organizations because employee turnover can affect productivity, recruitment costs, and workforce stability.

This project analyses the IBM HR Analytics Employee Attrition & Performance dataset to understand patterns in employee turnover and explore how factors such as age, department, monthly income, overtime, job satisfaction, and years at the company relate to attrition.

## Project Objectives

- Understand employee attrition patterns.
- Analyse demographic and job-related factors.
- Explore relationships between overtime, income, job satisfaction, and attrition.
- Compare attrition across different departments.
- Create meaningful data visualizations.
- Develop an interactive HR analytics dashboard using Streamlit.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Jupyter Notebook | Exploratory data analysis |
| Streamlit | Interactive dashboard |
| Git & GitHub | Version control |

## Project Structure

```text
Employee Attrition Analysis/
│
├── data/
│   └── employee_data.csv
│
├── notebooks/
│   └── Employee_Attrition_Analysis.ipynb
│
├── visualizations/
│   ├── age_attrition.png
│   ├── attrition_distribution.png
│   ├── department_attrition.png
│   └── overtime_attrition.png
│
├── dashboard/
│   └── app.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Key Analysis Areas

- **Department-wise Attrition:** Comparison of employee attrition across departments.
- **Age Analysis:** Exploration of attrition patterns across employee age groups.
- **Monthly Income:** Examination of income differences in relation to attrition.
- **Overtime Analysis:** Exploration of attrition among employees working overtime.
- **Job Satisfaction:** Analysis of job satisfaction and employee attrition.
- **Years at Company:** Examination of employee tenure and attrition patterns.

## Key Business Insights

The analysis of 1,470 employee records revealed the following insights:

- **Overall Attrition:** 16.12% of employees left the organization.
- **Department Analysis:** Sales recorded the highest attrition rate at 20.63%, followed by Human Resources at 19.05%.
- **Overtime Impact:** Employees working overtime had a 30.53% attrition rate, compared with 10.44% among employees not working overtime.
- **Monthly Income:** Employees who left had an average monthly income of 4,787.09, compared with 6,832.74 among employees who stayed.
- **Employee Tenure:** Employees who left had an average tenure of 5.13 years, compared with 7.37 years among employees who stayed.

**Conclusion:** The analysis highlights overtime, department, monthly income, and employee tenure as factors associated with employee attrition in this dataset. These findings can help HR teams identify areas for further investigation and employee retention strategies.

## Visualizations

The project includes visualizations covering:

- Overall employee attrition distribution.
- Age and attrition patterns.
- Department-wise attrition.
- Overtime and attrition.

## Interactive Dashboard
![Employee Attrition Analysis Dashboard](visualizations/dashboard_preview.png)

The project includes a Streamlit dashboard featuring:

- Total employee count.
- Employees who left the organization.
- Overall attrition rate.
- Department filter.
- Attrition visualizations.
- Employee data exploration.

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Tarun-Jyala/Employee-Attrition-Analysis.git
```

### 2. Navigate to the project directory

```bash
cd Employee-Attrition-Analysis
```

### 3. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 4. Download the dataset

Download the IBM HR Analytics Employee Attrition & Performance dataset from Kaggle:

https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset

Place the downloaded CSV file inside the `data/` folder and name it:

`employee_data.csv`

### 5. Run the dashboard

```bash
py -m streamlit run dashboard/app.py
```

The dashboard will open in your web browser.

## Dataset

**Source:** IBM HR Analytics Employee Attrition & Performance dataset.

**Platform:** Kaggle

The dataset contains employee-related information, including demographics, job roles, income, satisfaction, and attrition status.

Note: The dataset CSV is not included in this repository. Download it separately using the link above.

## Future Improvements

- Add predictive modelling to estimate employee attrition risk.
- Build an interactive employee-level filtering system.
- Add more advanced HR analytics visualizations.
- Explore machine learning classification models.

## Author

**Tarun Singh**

BCA Student | Aspiring Data Analyst

**GitHub:** https://github.com/Tarun-Jyala

## Machine Learning – Employee Attrition Prediction

This project also includes machine learning models to predict employee attrition using employee-related information.

### Models Implemented
- Logistic Regression
- Random Forest Classifier

### Model Performance Comparison

| Evaluation Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 75.17% | 82.65% |
| Precision | 0.35 | 0.45 |
| Recall | 0.64 | 0.40 |
| F1 Score | 0.45 | 0.43 |

### Key Findings
- Random Forest achieved higher overall accuracy.
- Logistic Regression achieved higher recall for identifying employees who left.
- Both models demonstrate different strengths when predicting employee attrition.

### Feature Importance Analysis

The Random Forest model identified these among its most important predictive features:

1. Monthly Income
2. Age
3. Total Working Years
4. Daily Rate
5. Years at Company
6. Monthly Rate
7. Distance From Home
8. Hourly Rate
9. Number of Companies Worked
10. Years With Current Manager

### Interactive Prediction Dashboard

The Streamlit dashboard includes:
- HR analytics overview and employee statistics.
- Department-wise attrition analysis.
- Overtime vs attrition visualization.
- Interactive employee information form.
- Logistic Regression and Random Forest model selection.
- Employee attrition prediction and estimated probability.
- Feature importance visualization.

**Note:** Model predictions are estimates, not certainties. Feature importance indicates predictive contribution, not causation.
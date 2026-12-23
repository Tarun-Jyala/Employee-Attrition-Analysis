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

## Visualizations

The project includes visualizations covering:

- Overall employee attrition distribution.
- Age and attrition patterns.
- Department-wise attrition.
- Overtime and attrition.

## Interactive Dashboard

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
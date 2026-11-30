# 🎓 Student Data Processing & Reporting System

**Developed by: Rakhi**

**Python Lab Assessment 2 | CSE601**

---

## 📌 Project Overview

The **Student Data Processing & Reporting System** is a Python-based application developed as part of Lab Assessment 2 for the subject **Problem Solving and Advanced Programming Concepts (CSE601)**.

The project demonstrates practical implementation of Python programming, data cleaning, data structures, NumPy, Pandas, statistical analysis, automated report generation and unit testing.

It processes student, sales and department datasets and transforms raw data into meaningful analytical insights and structured reports.

---

## 🎯 Project Objectives

- Load and process CSV datasets.
- Handle missing values, duplicate records and invalid data.
- Implement Python collections and data structures.
- Perform numerical analysis using NumPy.
- Perform data manipulation using Pandas.
- Calculate student grades and academic performance.
- Analyze sales and departmental performance.
- Generate automated CSV and text reports.
- Validate project functionality through unit testing.
- Implement modular and reusable Python code.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| NumPy | Numerical and statistical analysis |
| Pandas | Data cleaning and manipulation |
| CSV | Dataset storage |
| Unittest | Automated testing |
| PyCharm | Development environment |
| Git | Version control |
| GitHub | Repository management |
| Markdown | Project documentation |

---

## 📂 Project Structure

```text
student_data_processing/
│
├── data/
│   ├── students.csv
│   ├── students_clean.csv
│   ├── sales.csv
│   ├── sales_clean.csv
│   ├── departments.csv
│   └── departments_clean.csv
│
├── output/
│   ├── student_report.txt
│   ├── sales_report.txt
│   ├── data_quality_report.txt
│   ├── student_analysis.csv
│   └── sales_analysis.csv
│
├── tests/
│   ├── test_project.py
│   └── test_log.md
│
├── main.py
├── data_loader.py
├── data_cleaning.py
├── collections_ops.py
├── numpy_analysis.py
├── pandas_analysis.py
├── reports.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📚 Module Description

| Module | Description |
|---|---|
| `main.py` | Main application and workflow execution |
| `data_loader.py` | Loads CSV files and record-based datasets |
| `data_cleaning.py` | Handles missing values, duplicates and invalid records |
| `collections_ops.py` | Implements Python collection operations |
| `numpy_analysis.py` | Performs numerical and statistical calculations |
| `pandas_analysis.py` | Performs filtering, sorting, grouping and data analysis |
| `reports.py` | Generates structured analytical reports |
| `test_project.py` | Contains automated unit tests |
| `test_log.md` | Documents test execution results |
| `requirements.txt` | Lists project dependencies |

---

## ⚙️ Project Workflow

```text
Raw CSV Datasets
       ↓
Data Loading
       ↓
Data Cleaning and Validation
       ↓
Python Collections
       ↓
NumPy Statistical Analysis
       ↓
Pandas Data Analysis
       ↓
Automated Report Generation
       ↓
Unit Testing and Validation
```

---

## 🧹 Data Cleaning

The project implements the following data cleaning operations:

- Duplicate record removal
- Missing numerical value handling using median
- Missing categorical value handling
- Invalid data identification
- Data type conversion
- Data validation
- Cleaned dataset generation

### Student Data Cleaning Results

| Metric | Result |
|---|---:|
| Original records | 20 |
| Cleaned records | 18 |
| Duplicate records | 2 |
| Invalid values identified | 1 |
| Numerical values filled | 3 |
| Text values filled | 1 |

---

## 📊 Student Performance Analysis

The student analysis module evaluates academic performance using statistical calculations, grade assignment and departmental grouping.

| Performance Metric | Result |
|---|---:|
| Total students | 18 |
| Passed students | 16 |
| Failed students | 2 |
| Pass percentage | 88.89% |
| Average percentage | 74.43% |
| Highest percentage | 93.67% |
| Lowest percentage | 35.00% |

### Department-wise Performance

| Department | Students | Average Percentage |
|---|---:|---:|
| CSE | 7 | 80.48% |
| ECE | 6 | 77.44% |
| MECH | 5 | 62.33% |

### Key Findings

- CSE achieved the highest departmental average.
- 16 out of 18 students successfully passed.
- The overall average student percentage was 74.43%.
- Department-wise grouping helps identify differences in academic performance.

---

## 💰 Sales Data Analysis

The sales analysis module processes transaction records and generates product-wise, region-wise and monthly sales insights.

| Sales Metric | Result |
|---|---:|
| Original records | 20 |
| Cleaned records | 18 |
| Total sales | ₹8,08,100 |
| Average sales | ₹44,894.44 |
| Highest revenue product | Laptop |
| Laptop revenue | ₹4,31,000 |
| Lowest revenue product | Pen |
| Pen revenue | ₹1,000 |
| Highest revenue region | West |
| West region revenue | ₹2,35,000 |

### Monthly Sales Summary

| Month | Total Sales |
|---|---:|
| January | ₹37,500 |
| February | ₹87,000 |
| March | ₹3,43,800 |
| April | ₹3,39,800 |
| **Total** | **₹8,08,100** |

---

## 📈 NumPy Implementation

NumPy is used to perform numerical and statistical operations, including:

- Array-based calculations
- Mean and median
- Minimum and maximum values
- Numerical data processing
- Statistical performance analysis

---

## 🐼 Pandas Implementation

Pandas is used for structured data processing and analytical operations, including:

- DataFrame creation
- CSV file processing
- Missing value handling
- Duplicate removal
- Data filtering
- Data sorting
- Grouping and aggregation
- Frequency analysis
- Grade assignment
- Sales data preparation
- CSV report generation

---

## 📑 Generated Reports

All generated reports are stored inside the `output/` directory.

| Report | Description |
|---|---|
| `student_report.txt` | Student academic performance summary |
| `sales_report.txt` | Sales performance summary |
| `data_quality_report.txt` | Data cleaning and quality statistics |
| `student_analysis.csv` | Processed student analysis |
| `sales_analysis.csv` | Processed sales analysis |

The reports provide structured results that can be used for further analysis and decision-making.

---

## 🚀 Installation and Execution

### 1. Prerequisites

Make sure the following software is installed:

- Python 3
- Git
- PyCharm or another Python IDE

### 2. Clone the Repository

```bash
git clone https://github.com/rakhi-codes01/Student_Data_Processing.git
```

### 3. Navigate to the Project Directory

```bash
cd Student_Data_Processing
```

### 4. Create a Virtual Environment

```bash
python -m venv .venv
```

### 5. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

For Linux or macOS:

```bash
source .venv/bin/activate
```

### 6. Install Dependencies

```bash
pip install -r requirements.txt
```

Required Python libraries:

```text
numpy
pandas
```

### 7. Run the Application

```bash
python main.py
```

Follow the application menu to execute the required operations.

Select option `5` to execute the complete processing workflow.

### 8. View Generated Reports

Open the `output/` directory to access the generated CSV and text reports.

---

## 🧪 Automated Unit Testing

The project uses Python's built-in `unittest` framework to validate implemented functionality.

Run all tests using:

```bash
python -m unittest discover -s tests -v
```

### Test Execution Summary

| Metric | Result |
|---|---:|
| Implemented tests | 20 |
| Passed tests | 20 |
| Failed tests | 0 |
| Errors | 0 |
| Test pass rate | 100% |

```text
Ran 20 tests

OK
```

All 20 implemented unit tests executed successfully. Detailed test results are available in `tests/test_log.md`.

Passing these tests confirms the tested functionality but does not guarantee coverage of every possible input or edge case.

---

## ✨ Key Features

- Modular Python architecture
- Automated data cleaning
- Missing value handling
- Duplicate detection
- Statistical analysis
- Student grade calculation
- Department-wise performance analysis
- Product-wise sales analysis
- Region-wise sales analysis
- Monthly sales analysis
- Automated report generation
- CSV and text file exports
- Automated unit testing
- GitHub version control
- Reusable Python modules

---

## 🔮 Future Enhancements

- Interactive dashboards using Power BI
- Data visualization using Matplotlib
- Database integration using MySQL
- Graphical user interface
- Advanced exception handling
- Additional automated test coverage
- Predictive analysis using machine learning

---

## 🎓 Academic Information

| Field | Details                                           |
|---|---------------------------------------------------|
| Developer | Rakhi                                             |
| Subject | Problem Solving and Advanced Programming Concepts |
| Subject Code | CSE601                                            |
| Assessment | Lab Assessment 2                                  |
| Project | Student Data Processing & Reporting System        |
| Specialization | Artificial Intelligence and Machine Learning      |

---

## 📝 Conclusion

The Student Data Processing & Reporting System demonstrates the practical application of Python programming and data analytics concepts.

The project successfully integrates data loading, data cleaning, Python collections, NumPy, Pandas, report generation and automated testing into a modular application.

The generated reports transform raw datasets into meaningful information and demonstrate the importance of data quality, statistical analysis and structured programming.

All 20 implemented automated tests passed successfully.

---

## 👨‍💻 About the Developer

**Rakhi**

Interested in Python programming, artificial intelligence, machine learning, data analytics and software development.

**GitHub:** [rakhi-codes01](https://github.com/TechPankajsoni)

---

## 🔗 Repository

[View Project on GitHub](https://github.com/TechPankajsoni/2601940058_LA2_python)

---

## 📢 Academic Disclaimer

This project was developed for academic learning and laboratory assessment purposes.

---

**Designed and Developed by Rakhi**

**Python • NumPy • Pandas • Data Analytics • Automated Testing**

⭐ **Project Status: Completed**


from datetime import date
from pathlib import Path


def save_report(filename, content):
    """Print and export a text report."""

    folder = Path(__file__).resolve().parent / "output"
    folder.mkdir(exist_ok=True)

    print(content)

    (folder / filename).write_text(
        content, encoding="utf-8"
    )


def student_report(df):
    """Generate student performance report."""

    if df.empty:
        print("No data available")
        return

    department = df.groupby("department").agg(
        students=("student_id", "count"),
        average=("percentage", "mean")
    ).round(2)

    top = df.nlargest(5, "total")
    bottom = df.nsmallest(5, "total")

    concerns = df[df["attendance_pct"] < 75]

    columns = ["name", "percentage", "grade"]

    report = f"""
========================================
STUDENT PERFORMANCE REPORT
Date: {date.today()}
========================================

Total Students: {len(df)}
Overall Average: {df['percentage'].mean():.2f}%
Highest Percentage: {df['percentage'].max():.2f}%
Lowest Percentage: {df['percentage'].min():.2f}%
Passed: {(df['result'] == 'Pass').sum()}
Failed: {(df['result'] == 'Fail').sum()}

DEPARTMENT SUMMARY
{department.to_string()}

TOP 5 STUDENTS
{top[columns].round(2).to_string(index=False)}

BOTTOM 5 STUDENTS
{bottom[columns].round(2).to_string(index=False)}

GRADE DISTRIBUTION
{df['grade'].value_counts().to_string()}

ATTENDANCE CONCERNS
{concerns[['name', 'attendance_pct', 'city']].to_string(index=False)}

INSIGHTS
{department['average'].idxmax()} has the highest
department average of {department['average'].max():.2f}%.
"""

    save_report("student_report.txt", report)


def sales_report(df):
    """Generate business sales report."""

    if df.empty:
        print("No data available")
        return

    region = df.groupby("region")["revenue"].sum()
    category = df.groupby("category")["revenue"].sum()
    product = df.groupby("product")["revenue"].sum()
    monthly = df.groupby("month")["revenue"].sum()

    report = f"""
========================================
BUSINESS SALES REPORT
Date: {date.today()}
========================================

Total Orders: {len(df)}
Total Revenue: Rs. {df['revenue'].sum():,.2f}
Average Order Value: Rs. {df['revenue'].mean():,.2f}

REVENUE BY REGION
{region.round(2).to_string()}

REVENUE BY CATEGORY
{category.round(2).to_string()}

MONTHLY SALES
{monthly.round(2).to_string()}

BEST PRODUCT
{product.idxmax()}: Rs. {product.max():,.2f}

WORST PRODUCT
{product.idxmin()}: Rs. {product.min():,.2f}

INSIGHTS
{region.idxmax()} generates the highest regional revenue.
"""

    save_report("sales_report.txt", report)


def data_quality_report(student_summary, sales_summary):
    """Generate combined data quality report."""

    report = f"""
========================================
DATA QUALITY REPORT
Date: {date.today()}
========================================
"""

    for title, summary in [
        ("STUDENT DATA", student_summary),
        ("SALES DATA", sales_summary)
    ]:
        report += "\n" + title + "\n"

        for key, value in summary.items():
            report += f"{key}: {value}\n"

    save_report("data_quality_report.txt", report)

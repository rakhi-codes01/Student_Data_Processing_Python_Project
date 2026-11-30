
from pathlib import Path

from data_loader import load_csv, load_from_records
from data_cleaning import clean_data
from collections_ops import collections_analysis
from numpy_analysis import numpy_analysis

from pandas_analysis import (
    assign_grades,
    dataframe_analysis,
    filtering_analysis,
    sorting_analysis,
    grouping_analysis,
    frequency_analysis,
    prepare_sales
)

from reports import (
    student_report,
    sales_report,
    data_quality_report
)

def main():
    """Run the complete data processing pipeline."""
    base = Path(__file__).resolve().parent
    data = base / "data"
    output = base / "output"

    output.mkdir(exist_ok=True)

    print("=" * 60)
    print("STUDENT DATA PROCESSING & REPORTING SYSTEM")
    print("=" * 60)

    students = load_csv(data / "students.csv", [
        "student_id", "name", "department", "gender",
        "maths", "science", "english",
        "attendance_pct", "city"
    ])

    sales = load_csv(data / "sales.csv", [
        "order_id", "product", "category", "region",
        "quantity", "unit_price", "order_date"
    ])

    departments = load_csv(data / "departments.csv", [
        "department", "HOD", "building"
    ])

    if any(df is None for df in [
        students, sales, departments
    ]):
        print("Unable to continue. Check input files.")
        return

    students, student_summary = clean_data(students)
    sales, sales_summary = clean_data(sales)

    if students.empty or sales.empty:
        print("No data available after cleaning")
        return

    students.to_csv(data / "students_clean.csv", index=False)
    sales.to_csv(data / "sales_clean.csv", index=False)

    departments = departments.drop_duplicates("department")
    departments.to_csv(
        data / "departments_clean.csv", index=False
    )

    students = assign_grades(students)
    sales = prepare_sales(sales)

    records = students.to_dict("records")
    rebuilt = load_from_records(records)
    print("DataFrame from records:\n", rebuilt.head())

    collections_analysis(students)
    numpy_analysis(students)
    dataframe_analysis(students, departments)

    filtering_analysis(students, sales)

    try:
        n = int(input("Enter Top/Bottom N (default 5): ") or 5)
        n = max(1, n)
    except ValueError:
        n = 5

    sorting_analysis(students, n)
    grouping_analysis(students, sales)
    frequency_analysis(students, sales)

    student_report(students)
    sales_report(sales)
    data_quality_report(student_summary, sales_summary)

    students.to_csv(
        output / "student_analysis.csv", index=False
    )

    sales.to_csv(
        output / "sales_analysis.csv", index=False
    )

    print("\nPROJECT COMPLETED SUCCESSFULLY")
    print("Reports saved in output folder.")

if __name__ == "__main__":
    main()

import pandas as pd
import numpy as np

def assign_grades(df):
    """Create derived student columns."""
    df = df.copy()

    subjects = ["maths", "science", "english"]

    df["total"] = df[subjects].sum(axis=1)
    df["average"] = df[subjects].mean(axis=1)
    df["percentage"] = (df["total"] / 300) * 100

    df["grade"] = pd.cut(
        df["percentage"],
        bins=[0, 35, 50, 60, 70, 80, 90, np.inf],
        labels=["F", "E", "D", "C", "B", "A", "A+"],
        right=False
    )

    df["result"] = np.where(
        df[subjects].min(axis=1) >= 35,
        "Pass",
        "Fail"
    )

    df["rank"] = df["total"].rank(
        ascending=False, method="min"
    ).astype(int)

    df["remark"] = df["result"].map({
        "Pass": "Qualified",
        "Fail": "Needs Improvement"
    })

    return df

def dataframe_analysis(df, departments):
    """Demonstrate Series and DataFrame operations."""
    print("\n--- PANDAS ANALYSIS ---")

    series = pd.Series(
        df["total"].to_numpy(),
        index=df["name"],
        name="Total Marks"
    )

    print("Pandas Series:\n", series)
    print("Series Average:", series.mean())

    print(df.head())
    print(df.tail())
    print(df.describe())
    df.info()

    renamed = df.rename(columns={"name": "student_name"})
    print("Renamed:\n", renamed.head())

    reordered = df[["student_id", "name", "total", "grade"]]
    print("Reordered:\n", reordered.head())

    print("Dropped column:\n", df.drop(columns=["city"]).head())

    merged = df.merge(
        departments, on="department", how="left"
    )

    print("Merged Data:\n", merged.head())

    return merged

def show_filter(title, result):
    """Display matching records."""
    print("\nFilter:", title)
    print("Matching Records:", len(result))

    if result.empty:
        print("No matching records")
    else:
        numeric_cols=result.select_dtypes(include="number").columns
        result[numeric_cols] = result[numeric_cols].round(2)
        print(result.to_string(index=False))

def filter_students(df, **conditions):
    """Filter students by exact column values."""
    result = df

    for column, value in conditions.items():
        result = result[result[column] == value]

    return result

def filtering_analysis(df, sales):
    """Demonstrate student and sales filtering."""
    show_filter("Maths above 80", df[df["maths"] > 80])

    show_filter(
        "CSE and attendance >= 75",
        df[(df["department"] == "CSE") &
           (df["attendance_pct"] >= 75)]
    )

    show_filter(
        "CSE or ECE",
        df[(df["department"] == "CSE") |
           (df["department"] == "ECE")]
    )

    show_filter(
        "Department membership",
        df[df["department"].isin(["CSE", "ECE"])]
    )

    show_filter("North Region",
                sales[sales["region"] == "North"])

    show_filter("Electronics",
                sales[sales["category"] == "Electronics"])

    show_filter("Revenue above 50000",
                sales[sales["revenue"] > 50000])

def sort_data(df, columns, ascending=True):
    """Sort by one or multiple columns."""
    return df.sort_values(columns, ascending=ascending)

def sorting_analysis(df, n=5):
    """Display sorting, ranking and top/bottom records."""
    print("\n--- SORTING ---")

    print(sort_data(df, "maths", True))
    print(sort_data(df, "total", False))

    print(sort_data(
        df,
        ["department", "total"],
        [True, False]
    ))

    print("Top Students:\n", df.nlargest(n, "total"))
    print("Bottom Students:\n", df.nsmallest(n, "total"))

    print("Ranking:\n",
          df[["name", "total", "rank"]].sort_values("rank"))


def group_summary(df, by, aggregations):
    """Group and aggregate a DataFrame."""
    return df.groupby(by).agg(**aggregations).round(2)

def grouping_analysis(df, sales):
    """Perform student and business grouping."""
    print("\n--- GROUPING AND AGGREGATION ---")

    for column in ["department", "gender", "city"]:
        print("\nGroup by:", column)

        print(df.groupby(column)[
            ["maths", "science", "english", "total"]
        ].agg(["mean", "min", "max", "count"]).round(2))

    print("\nDepartment and Gender:")
    print(df.groupby(
        ["department", "gender"]
    )["percentage"].agg(["mean", "count"]).round(2))

    for column in ["region", "category", "product"]:
        print("\nSales by:", column)

        print(group_summary(sales, column, {
            "total_revenue": ("revenue", "sum"),
            "average_quantity": ("quantity", "mean"),
            "order_count": ("order_id", "count")
        }))

    print("\nRevenue Pivot Table:")

    pivot = pd.pivot_table(
        sales,
        values="revenue",
        index="region",
        columns="category",
        aggfunc="sum",
        fill_value=0
    )

    print(pivot.round(2))


def frequency_analysis(df, sales):
    """Calculate categorical frequency distributions."""
    print("\n--- FREQUENCY ANALYSIS ---")

    datasets = [
        (df, ["department", "gender", "city", "grade", "result"]),
        (sales, ["product", "category", "region"])
    ]

    for data, columns in datasets:
        for col in columns:
            counts = data[col].value_counts()
            percentages = data[col].value_counts(
                normalize=True
            ) * 100

            table = pd.DataFrame({
                "Count": counts,
                "Percentage": percentages.round(2)
            })

            print("\nFrequency of:", col)
            print(table)

            observed = counts[counts > 0]

            if not observed.empty:
                print("Most Frequent:", observed.idxmax())
                print("Least Frequent:", observed.idxmin())

    print("\nDepartment vs Gender:")
    print(pd.crosstab(df["department"], df["gender"]))

def prepare_sales(df):
    """Calculate revenue and convert order dates."""
    df = df.copy()

    df["revenue"] = df["quantity"] * df["unit_price"]

    df["order_date"] = pd.to_datetime(
        df["order_date"], errors="coerce"
    )

    df["month"] = df["order_date"].dt.to_period("M")

    print("\nMonthly Sales:")
    print(df.groupby("month")["revenue"].sum().round(2))

    return df
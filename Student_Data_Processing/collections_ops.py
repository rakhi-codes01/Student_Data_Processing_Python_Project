
SUBJECTS = ("maths", "science", "english")
GRADE_BANDS = (0, 35, 50, 60, 70, 80, 90, 100)


def count_frequency(items):
    """Count items using a dictionary."""
    frequency = {}

    for item in items:
        frequency[item] = frequency.get(item, 0) + 1

    return frequency


def unique_values(records, key):
    """Return unique values using a set."""
    return {record[key] for record in records}


def collections_analysis(df):
    """Demonstrate Python collections."""

    records = df.to_dict("records")

    print("\n--- PYTHON COLLECTIONS ---")

    print("List:", records[:2])
    print("Dictionary:", records[0])
    print("Subjects tuple:", SUBJECTS)
    print("Grade boundaries:", GRADE_BANDS)

    print("Unique departments:",
          sorted(unique_values(records, "department")))

    print("Unique cities:",
          sorted(unique_values(records, "city")))

    print("Department frequency:",
          count_frequency(df["department"].tolist()))

    cse = set(
        df[df["department"] == "CSE"]["student_id"]
    )

    attendance = set(
        df[df["attendance_pct"] > 75]["student_id"]
    )

    print("Intersection:", sorted(cse & attendance))
    print("Union:", sorted(cse | attendance))
    print("Difference:", sorted(cse - attendance))

    sorted_records = sorted(
        records,
        key=lambda student: student["total"],
        reverse=True
    )

    print("Top 5 Students:", sorted_records[:5])

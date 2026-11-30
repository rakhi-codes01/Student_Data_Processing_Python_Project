
import numpy as np

def numpy_statistics(array):
    """Calculate numerical statistics."""
    return {
        "Mean": np.mean(array, axis=0),
        "Median": np.median(array, axis=0),
        "Standard Deviation": np.std(array, axis=0),
        "Variance": np.var(array, axis=0),
        "Minimum": np.min(array, axis=0),
        "Maximum": np.max(array, axis=0),
        "Percentiles": np.percentile(
            array, [25, 50, 75], axis=0
        )
    }

def numpy_analysis(df):
    """Perform vectorised marks analysis."""
    marks = df[["maths", "science", "english"]].to_numpy()

    if marks.ndim != 2 or marks.shape[1] != 3 or not marks.size:
        print("Invalid or empty marks array")
        return

    print("\n--- NUMPY ANALYSIS ---")
    print("Shape:", marks.shape)
    print("Data type:", marks.dtype)
    print("Dimensions:", marks.ndim)
    print("Size:", marks.size)

    print("First student:", marks[0])
    print("First five students:\n", marks[:5])

    for key, value in numpy_statistics(marks).items():
        print(key, ":", np.round(value, 2))

    totals = marks.sum(axis=1)
    averages = marks.mean(axis=1)

    print("Student totals:", totals)
    print("Student averages:", averages.round(2))
    print("Subject averages:", marks.mean(axis=0).round(2))

    print("Failing marks:", marks[marks < 35])

    minimum = marks.min()
    maximum = marks.max()

    if maximum != minimum:
        normalized = (marks - minimum) / (maximum - minimum)
    else:
        normalized = np.zeros_like(marks)

    print("Normalized marks:\n", normalized.round(2))

    result = np.where(
        marks.min(axis=1) >= 35, "Pass", "Fail"
    )

    print("Results:", result)
    print("Failing students:", np.sum(result == "Fail"))

    ranking = np.argsort(-totals, kind="stable")

    print("Ranking order:", df.iloc[ranking]["name"].tolist())

    grace_marks = np.clip(marks + 5, 0, 100)

    print("Grace marks:\n", grace_marks)
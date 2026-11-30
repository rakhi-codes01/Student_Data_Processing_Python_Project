
import pandas as pd


def load_csv(path, required_columns=None):
    """Load and validate a CSV file."""
    try:
        df = pd.read_csv(path)

        if df.empty:
            print("File is empty:", path)
            return None

        if required_columns:
            missing = set(required_columns) - set(df.columns)

            if missing:
                print("Missing columns:", missing)
                return None

        print("\nFile loaded:", path)
        print("Shape:", df.shape)
        print("Columns:", df.columns.tolist())
        print("Data Types:\n", df.dtypes)
        print("First 5 Rows:\n", df.head())

        return df

    except FileNotFoundError:
        print("File not found:", path)

    except pd.errors.EmptyDataError:
        print("File is empty:", path)

    except pd.errors.ParserError:
        print("Invalid CSV:", path)

    return None


def load_from_records(records):
    """Create a DataFrame from dictionaries."""
    return pd.DataFrame(records)

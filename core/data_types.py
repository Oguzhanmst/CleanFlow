import pandas as pd

def get_data_types(df: pd.DataFrame) -> list:

    data_types = []

    for column_name, dtype in df.dtypes.items():
        data_types.append(
            {
                "column": column_name,
                "dtype": str(dtype),
                "missing": int(df[column_name].isnull().sum()),
                "unique": int(df[column_name].nunique()),
            }
        )

    return data_types
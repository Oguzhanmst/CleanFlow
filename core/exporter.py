import pandas as pd

def export_csv(df: pd.DataFrame, file_path: str):
    df.to_csv(file_path, index=False)

def export_excel(df: pd.DataFrame, file_path: str):
    df.to_excel(file_path, index=False)
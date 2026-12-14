import numpy as np
import pandas as pd
from .line_print import header, linebreaker

def DataProfiler(df):
    header("Data Profiling Report")

    # ---------------- Phase 1 ----------------
    header("Dataset Overview")
    print('Total Number Of Rows And Columns', df.shape)
    linebreaker()
    
    print('Columns in Dataset')
    print(df.columns.to_list())
    linebreaker()
    
    print("Data Types of Columns")
    print(df.dtypes)
    linebreaker()
    
    print("Sample record of Dataset")
    print(df.head(8))
    linebreaker()

    # ---------------- Phase 2 ----------------
    header("Completeness, Duplicates & Statistics")
    
    print("Missing Values, Unique Values in Dataset")
    Missing =pd.DataFrame({
        'Column': df.columns,
        'Total Rows' : len(df),
        'Total Missing Rows' : df.isna().sum().values,
        'Non-Missing Rows': len(df) -  df.isna().sum().values,
        'Missing %': np.round(df.isna().sum().values * 100 / len(df), 2).astype(str) + '%',
        "Unique Values" : df.nunique()
    })
    print(Missing)
    linebreaker()
    
    print("Total Number of Duplicated Rows : ", int(df.duplicated().sum()) )
    linebreaker()
    
    Numeric_cols = df.select_dtypes(include=["number"]).columns.to_list()
    if len(Numeric_cols) > 0:   
        print("Numeric Columns :", Numeric_cols)
        print("Stats about Numeric Columns")
        print(df[Numeric_cols].describe())
        linebreaker()

    # ---------------- Phase 3 ----------------
    header("Data Quality Checks")

    # Columns that are neither numbers, dates nor booleans
    text_cols = df.select_dtypes(exclude=["number", "datetime", "bool"]).columns

    for col in text_cols:
        s = df[col].dropna().astype(str)
        clean = s.str.strip().str.lower()

        print(f"--- {col} ---")
        print("Top values:")
        print(s.value_counts().head(5))

        # Missing values disguised as text
        fake_missing = clean.isin(["", "na", "n/a", "null", "none", "nan", "?", "-"]).sum()
        print("Disguised missing values:", fake_missing)

        # Spacing and capitalisation problems
        print("Values with extra spaces:", (s != s.str.strip()).sum())
        print("Duplicate categories due to case/space:", s.nunique() - clean.nunique())

        # Numbers or dates stored as text
        if pd.to_numeric(clean.str.replace(",", ""), errors="coerce").notna().mean() > 0.8:
            print("Looks like a NUMERIC column stored as text")
        elif pd.to_datetime(s, errors="coerce", format="mixed").notna().mean() > 0.8:
            print("Looks like a DATE column stored as text")
        linebreaker()

    # Columns that carry no information, or look like IDs
    nunique = df.nunique()
    print("Constant columns:", nunique[nunique <= 1].index.to_list())
    print("All-unique columns (possible IDs):", nunique[nunique == len(df)].index.to_list())
    linebreaker()

    # Outliers using the IQR rule
    print("Outliers per numeric column")
    for col in df.select_dtypes(include="number").columns:
        q1, q3 = df[col].quantile([0.25, 0.75])
        iqr = q3 - q1
        outliers = ((df[col] < q1 - 1.5 * iqr) | (df[col] > q3 + 1.5 * iqr)).sum()
        print(f"{col}: {outliers} outliers, {(df[col] < 0).sum()} negative values")
    linebreaker()

    header()
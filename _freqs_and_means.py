import pandas as pd
# 1a. Create Frequencies and Descriptions of the Data 
def frequency_table(df, col, target="is_fraud"):
    """
    Create a frequency table for one column, including fraud counts
    Parameters:
    df (pd.DataFrame): The input DataFrame.
    col (str): The column to summarize.
    target (str): The 0/1 column that marks fraud.
    Returns:
    pd.DataFrame: Counts, percents, cumulative totals, and fraud for each value.
    """
    freq = pd.crosstab(index=df[col], columns="count")
    freq.columns.name = None  # remove the extra "col_0" label
    freq["Percent"] = 100 * freq["count"] / freq["count"].sum()
    freq["Cum Frequency"] = freq["count"].cumsum()
    freq["Cum Percent"] = freq["Percent"].cumsum()
    freq["Fraud Count"] = df.groupby(col)[target].sum()
    freq["Fraud Percent"] = 100 * freq["Fraud Count"] / freq["count"]

    return freq.round(2)


# 1b. Create Means of the Data
def means_table(df, cols, by=None):
    """Count, min, P25, mean, P75 and max, similar to PROC MEANS."""
    data = df if by is None else df.groupby(by)
    stats = ["count", "min", "25%", "mean", "75%", "max"]
    tables = {col: data[col].describe()[stats] for col in cols}

    if by is None:
        result = pd.DataFrame(tables).T
    else:
        result = pd.concat(tables, names=["variable"])

    return result.rename(columns={"25%": "p25", "75%": "p75"}).round(2)
import pandas as pd


def clean_data(file_path):
    df = pd.read_csv(file_path)

    # Fill missing sales values with mean
    df["Sales Amount"].fillna(df["Sales Amount"].mean(), inplace=True)

    # Drop rows where 'Customer Age' is missing 
    df.dropna(subset=["Customer Age"], inplace=True)

    # Fix negative values
    df["Sales Amount"] = df["Sales Amount"].abs()

    return df
df = clean_data('sales_data.csv')
print(df.head(5))
print(df.info())
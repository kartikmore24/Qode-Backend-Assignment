import pandas as pd

def clean_data(df):
    """
    Clean and normalize tweet text
    """
    df.drop_duplicates(subset=["timestamp", "content"], inplace=True)
    df["content"] = df["content"].str.replace(r"\s+", " ", regex=True).str.strip()
    df = df.dropna(subset=["content"])
    return df

def save_parquet(df, path="sample_output/tweets.parquet"):
    df.to_parquet(path, engine="pyarrow", index=False)
    print(f"Saved cleaned data to {path}")

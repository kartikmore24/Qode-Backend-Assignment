import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
import matplotlib.pyplot as plt

def generate_signals(df):
    """
    Convert text to numerical signals using TF-IDF.
    Handles empty or stopword-only content gracefully.
    """
    if df.empty or "content" not in df.columns:
        print("⚠️ No tweet content found for signal generation.")
        df["signal_strength"] = []
        return df, None

    # Drop rows with empty text
    df = df[df["content"].str.strip().astype(bool)]

    if df.empty:
        print("⚠️ No valid text after cleaning.")
        df["signal_strength"] = []
        return df, None

    try:
        vectorizer = TfidfVectorizer(max_features=500)
        tfidf_matrix = vectorizer.fit_transform(df["content"])

        # Simple composite signal: mean TF-IDF score per tweet
        df["signal_strength"] = tfidf_matrix.mean(axis=1).A1
        return df, vectorizer

    except ValueError as e:
        print(f"⚠️ Skipping signal generation: {e}")
        df["signal_strength"] = []
        return df, None

def visualize_signals(df, sample_size=500):
    """
    Memory-efficient visualization
    """
    sample = df.sample(min(sample_size, len(df)))
    plt.scatter(range(len(sample)), sample["signal_strength"], alpha=0.6)
    plt.title("Tweet Signal Strengths (Sample)")
    plt.xlabel("Tweet Index")
    plt.ylabel("Signal Strength")
    plt.savefig("sample_output/signal_plot.png")
    print("Visualization saved at sample_output/signal_plot.png")

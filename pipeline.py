import pandas as pd
import numpy as np


def generate_data(n=1000, seed=42):
    """Step 1: Synthetic sales data banao."""
    np.random.seed(seed)
    df = pd.DataFrame({
        "customer_id": range(1, n + 1),
        "gender": np.random.choice(["Male", "Female"], n),
        "city": np.random.choice(["Islamabad", "Lahore", "Karachi"], n),
        "customer_type": np.random.choice(["New", "Repeat"], n, p=[0.6, 0.4]),
        "order_value": np.random.randint(500, 8000, n),
    })
    df.loc[df["customer_type"] == "Repeat", "order_value"] += 1200
    return df


def clean_data(df):
    """Step 2: Duplicates aur missing values hatao."""
    return df.drop_duplicates().dropna()


def analyze(df):
    """Step 3: Group wise count aur average nikalo."""
    for col in ["customer_type", "city", "gender"]:
        print(f"\nOrder value by {col}:")
        print(df.groupby(col)["order_value"].agg(["count", "mean"]).round(0))


def main():
    df = generate_data()
    df_clean = clean_data(df)
    df_clean.to_csv("sales_data_clean.csv", index=False)
    analyze(df_clean)


if __name__ == "__main__":
    main()

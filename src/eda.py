"""Week 1: first look at the credit card fraud dataset.

Run from the project root:
    python src/eda.py
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "creditcard.csv"
FIG_DIR = ROOT / "reports" / "figures"


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(
            f"{path} not found. Download creditcard.csv from Kaggle "
            "(mlg-ulb/creditcardfraud) and put it in the data/ folder."
        )
    df = pd.read_csv(path)
    # Time is seconds since the first transaction; turn it into hour of day
    df["hour"] = (df["Time"] // 3600) % 24
    return df


def class_balance(df: pd.DataFrame) -> pd.DataFrame:
    counts = df["Class"].value_counts().rename(index={0: "normal", 1: "fraud"})
    share = (counts / len(df) * 100).round(3)
    return pd.DataFrame({"count": counts, "percent": share})


def amount_summary(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("Class")["Amount"]
        .describe()[["mean", "50%", "max"]]
        .rename(index={0: "normal", 1: "fraud"}, columns={"50%": "median"})
        .round(2)
    )


def fraud_rate_by_hour(df: pd.DataFrame) -> pd.Series:
    return (df.groupby("hour")["Class"].mean() * 100).round(3)


def save_figures(df: pd.DataFrame) -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)

    # 1) Amount distribution, normal vs fraud
    fig, ax = plt.subplots(figsize=(7, 4))
    for label, name in [(0, "normal"), (1, "fraud")]:
        ax.hist(df.loc[df["Class"] == label, "Amount"].clip(upper=500),
                bins=50, alpha=0.6, density=True, label=name)
    ax.set_xlabel("Amount (clipped at 500)")
    ax.set_ylabel("Density")
    ax.set_title("Transaction amount: normal vs fraud")
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIG_DIR / "amount_distribution.png", dpi=120)
    plt.close(fig)

    # 2) Fraud rate by hour of day
    rate = fraud_rate_by_hour(df)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(rate.index, rate.values)
    ax.set_xlabel("Hour of day")
    ax.set_ylabel("Fraud rate (%)")
    ax.set_title("Fraud rate by hour")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fraud_rate_by_hour.png", dpi=120)
    plt.close(fig)


def main() -> None:
    df = load_data()
    print(f"Rows: {len(df):,}  Columns: {df.shape[1]}")
    print(f"Missing values: {int(df.isna().sum().sum())}\n")

    print("Class balance")
    print(class_balance(df), "\n")

    print("Amount by class")
    print(amount_summary(df), "\n")

    rate = fraud_rate_by_hour(df)
    print(f"Highest fraud rate hour: {int(rate.idxmax())}:00 ({rate.max()}%)")

    save_figures(df)
    print(f"\nFigures saved to {FIG_DIR}")


if __name__ == "__main__":
    main()

"""Generate quarterly financial charts for annual report."""
import pandas as pd
import matplotlib.pyplot as plt

def create_revenue_chart(csv_path, output_dir="charts/"):
    df = pd.read_csv(csv_path)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(df.columns[1:], df.iloc[0, 1:])
    ax.set_title("Quarterly Revenue")
    fig.savefig(f"{output_dir}/revenue.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

if __name__ == "__main__":
    create_revenue_chart("data/revenue_q4.csv")


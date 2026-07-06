from bidi.algorithm import get_display
import matplotlib.pyplot as plt


def create_chart(result):
    # -----------------------------
    # ساخت نمودار
    # -----------------------------
    values = [
        result["total"],
        result["avg"]
    ]

    labels = [
        "مجموع فروش",
        "میانگین فروش"
    ]

    plt.figure(figsize=(6, 4))

    plt.bar(
        labels,
        values
    )

    plt.title("Sales Report")

    plt.savefig(
        "reports/chart.png",
        dpi=200
    )

    plt.close()


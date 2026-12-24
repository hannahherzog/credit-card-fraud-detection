import seaborn as sns

FRAUD = "#C8443C"    # red
LEGIT = "#8A97A8"    # gray-blue
ACCENT = "#555555"   # reference lines and notes

FRAUD_PALETTE = {0: LEGIT, 1: FRAUD}

def set_chart_style():
    """Apply the same look to every chart in the notebook."""
    sns.set_theme(
        style="whitegrid",
        palette=[LEGIT, FRAUD],
        rc={
            "figure.figsize": (10, 5),
            "axes.titlesize": 16,
            "axes.titleweight": "bold",
            "axes.titlelocation": "left",
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.spines.left": False,
            "axes.grid.axis": "y",
            "grid.color": "#E6E6E6",
        },
    )
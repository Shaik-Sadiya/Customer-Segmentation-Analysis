import os
import matplotlib.pyplot as plt
import seaborn as sns

# Project root folder
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Output folder
FIGURE_DIR = os.path.join(PROJECT_ROOT, "outputs", "figures")

os.makedirs(FIGURE_DIR, exist_ok=True)


def histogram(df, column):

    plt.figure(figsize=(8,5))

    sns.histplot(df[column], kde=True)

    plt.title(f"{column} Distribution")

    filename = column.lower().replace(" ", "_").replace("(", "").replace(")", "").replace("$","")

    plt.savefig(os.path.join(FIGURE_DIR, f"{filename}_histogram.png"))

    plt.show()


def boxplot(df, column):

    plt.figure(figsize=(8,5))

    sns.boxplot(x=df[column])

    plt.title(f"{column} Boxplot")

    filename = column.lower().replace(" ", "_").replace("(", "").replace(")", "").replace("$","")

    plt.savefig(os.path.join(FIGURE_DIR, f"{filename}_boxplot.png"))

    plt.show()


def correlation_heatmap(df):

    plt.figure(figsize=(8,6))

    sns.heatmap(df.corr(numeric_only=True),
                annot=True,
                cmap="coolwarm")

    plt.title("Correlation Heatmap")

    plt.savefig(os.path.join(FIGURE_DIR,"correlation_heatmap.png"))

    plt.show()
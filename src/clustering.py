import os
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from joblib import dump


PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

MODEL_DIR = os.path.join(PROJECT_ROOT, "outputs", "models")
FIGURE_DIR = os.path.join(PROJECT_ROOT, "outputs", "figures")

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(FIGURE_DIR, exist_ok=True)


def elbow_method(X):

    inertia = []

    for k in range(1, 11):

        model = KMeans(
            n_clusters=k,
            random_state=42,
            n_init=10
        )

        model.fit(X)

        inertia.append(model.inertia_)

    plt.figure(figsize=(8,5))

    plt.plot(range(1,11), inertia, marker="o")

    plt.xlabel("Number of Clusters")

    plt.ylabel("WCSS (Inertia)")

    plt.title("Elbow Method")

    plt.grid(True)

    plt.savefig(os.path.join(FIGURE_DIR,"elbow_method.png"))

    plt.show()


def train_model(X):

    model = KMeans(
        n_clusters=5,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X)

    dump(
        model,
        os.path.join(MODEL_DIR,"kmeans_model.pkl")
    )

    return model, labels


def silhouette(X, labels):

    score = silhouette_score(X, labels)

    print(f"Silhouette Score : {score:.3f}")
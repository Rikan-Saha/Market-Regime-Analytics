from sklearn.cluster import KMeans
import pandas as pd
from sklearn.cluster import KMeans
import pandas as pd
from src.db import write_table

def run_clustering(df, config):
    k = config["model"]["n_clusters"]

    model = KMeans(n_clusters=k, random_state=42)
    labels = model.fit_predict(df)

    result = pd.DataFrame({
        "year": df.index,
        "regime": labels
    })

    write_table(result, "regime_labels")

    return result


# def run_clustering(df, config):
#     k = config["model"]["n_clusters"]

#     model = KMeans(n_clusters=k, random_state=42)
#     labels = model.fit_predict(df)

#     result = pd.DataFrame({
#         "Year": df.index,
#         "Regime": labels
#     })

#     result.to_csv("outputs/regimes/regimes.csv", index=False)

#     return result
from sklearn.preprocessing import StandardScaler
from src.db import write_table
from sklearn.preprocessing import StandardScaler
import pandas as pd

def scale_features(df):
    scaler = StandardScaler()
    scaled = scaler.fit_transform(df)

    scaled_df = pd.DataFrame(scaled, columns=df.columns)
    scaled_df["year"] = df.index.values

    write_table(scaled_df, "scaled_features")

    return scaled_df.set_index("year")


# def scale_features(df):
#     scaler = StandardScaler()
#     scaled = scaler.fit_transform(df)

#     import pandas as pd
#     scaled_df = pd.DataFrame(scaled, index=df.index, columns=df.columns)

#     scaled_df.to_csv("outputs/features/scaled_features.csv")

#     return scaled_df
import pandas as pd

def load_data(config):
    path = config["data"]["input_path"]
    country = config["data"]["country"]

    df = pd.read_csv(path)

    # Filter country
    df = df[df["COUNTRY"] == country]

    # Identify year columns (1980–2030)
    year_cols = [col for col in df.columns if str(col).isdigit()]

    # Convert wide → long
    df_long = df.melt(
        id_vars=["COUNTRY", "INDICATOR"],
        value_vars=year_cols,
        var_name="Year",
        value_name="Value"
    )

    # Clean
    df_long["Year"] = df_long["Year"].astype(int)
    df_long = df_long.dropna(subset=["Value"])

    # Rename for consistency
    df_long = df_long.rename(columns={
        "COUNTRY": "Country",
        "INDICATOR": "Indicator"
    })

    return df_long
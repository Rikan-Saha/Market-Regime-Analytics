import pandas as pd
from src.db import write_table

def find_best_match(columns, include_keywords, exclude_keywords=None):
    exclude_keywords = exclude_keywords or []

    for col in columns:
        col_lower = col.lower()

        if all(k in col_lower for k in include_keywords):
            if not any(ex in col_lower for ex in exclude_keywords):
                return col
    return None

def build_features(df, config):

    pivot = df.pivot_table(
        index="Year",
        columns="Indicator",
        values="Value"
    )

    cols = pivot.columns.tolist()

    # ✅ Precise matching
    gdp_col = find_best_match(
        cols,
        include_keywords=["gdp", "percent change"],
        exclude_keywords=["per capita"]
    )

    inflation_col = find_best_match(
        cols,
        include_keywords=["cpi", "percent change"]
    )

    unemployment_col = find_best_match(
        cols,
        include_keywords=["unemployment"]
    )

    print("\n✅ Detected Columns:")
    print("GDP:", gdp_col)
    print("Inflation:", inflation_col)
    print("Unemployment:", unemployment_col)

    if not gdp_col or not inflation_col or not unemployment_col:
        raise ValueError(f"""
❌ Required indicators not found.

Available indicators sample:
{cols[:20]}
""")

    # ✅ Build features
    pivot["gdp_growth"] = pivot[gdp_col]
    pivot["inflation"] = pivot[inflation_col]
    pivot["unemployment"] = pivot[unemployment_col]

    final_df = pivot[["gdp_growth", "inflation", "unemployment"]]
    final_df = final_df.dropna().reset_index()
    
    write_table(final_df, "macro_features")

    return final_df.set_index("Year")





# def build_features(df, config):
#     country = config["data"]["country"]

#     df = df[df["COUNTRY"] == country]

#     pivot = df.pivot_table(
#         index="Year",
#         columns="Indicator",
#         values="Value"
#     )

#     pivot["gdp_growth"] = pivot["GDP"].pct_change()
#     pivot["inflation"] = pivot["CPI"]
#     pivot["unemployment"] = pivot["Unemployment"]

#     pivot = pivot.dropna().reset_index()

#     write_table(pivot, "macro_features")

#     return pivot.set_index("Year")

# def build_features(df, config):
#     country = config["data"]["country"]

#     df = df[df["Country"] == country]

#     pivot = df.pivot_table(
#         index="Year",
#         columns="Indicator",
#         values="Value"
#     )

#     pivot["GDP_GROWTH"] = pivot["GDP"].pct_change()
#     pivot["INFLATION"] = pivot["CPI"]
#     pivot["UNEMPLOYMENT"] = pivot["Unemployment"]

#     pivot = pivot.dropna()

#     pivot.to_csv("outputs/features/features.csv")

#     return pivot
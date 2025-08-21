import pandas as pd

# --- LOAD ---
df = pd.read_csv(
    r"C:\Users\Amy.Early\Documents\My Tableau Repository\Datasources\OrlandoCROSS\orlandoCROSS_Routes_joinosmld.csv",
    dtype={"osmId": str}, low_memory=False
)

# --- Build agg dict ---
id_col = "osmId"

# slice by position (ignoring the grouping key itself)
first_cols = df.columns[1:11]   # columns 1 through 10 (Python slice excludes end index 11)
mean_cols  = df.columns[11:]    # columns 11 to end

agg_dict = {col: "first" for col in first_cols}
agg_dict.update({col: "mean" for col in mean_cols})

# --- Aggregate ---
df_agg = (
    df.groupby(id_col, as_index=False)
      .agg(agg_dict)
)

# --- Optional: round numeric columns for neatness ---
df_agg[mean_cols] = df_agg[mean_cols].round(3)

# --- Save ---
df_agg.to_csv(
    r"C:\Users\Amy.Early\Documents\My Tableau Repository\Datasources\OrlandoCROSS\orlandoCROSS_Routes_joinosmld2.csv",
    index=False
)

print("Aggregated shape:", df_agg.shape)
print(df_agg.head())

import pandas as pd

# --- LOAD ---
df = pd.read_csv(
    r"C:\Users\Amy.Early\Documents\My Tableau Repository\Datasources\OrlandoCROSS\orlandoCROSS_Routes_osm.csv",
    dtype={"osmId": str}, low_memory=False
)
df_qtrhrly = pd.read_csv(
    r"C:\Users\Amy.Early\Documents\My Tableau Repository\Datasources\OrlandoCROSS\qtr-hourly-speeds_2024_orange_csv\qtr-hourly-speeds_2024_orange.csv",
    dtype={"osm_id": str}, low_memory=False
)
df_ffspeeds = pd.read_csv(
    r"C:\Users\Amy.Early\Documents\My Tableau Repository\Datasources\OrlandoCROSS\annual-speeds_2024_orange_csv\annual-speeds_2024_orange.csv",
    dtype={"osm_id": str}, low_memory=False
)
df_hrlyvols = pd.read_csv(
    r"C:\Users\Amy.Early\Documents\My Tableau Repository\Datasources\OrlandoCROSS\hourly-volumes_2024_orange_csv\hourly-volumes_2024_orange.csv",
    dtype={"osm_id": str}, low_memory=False
)

# Ensure common key
df["osm_id"] = df["osmId"].astype(str)

# --- Helper: rename metric columns to avoid collisions ---
def prefix_metrics(frame: pd.DataFrame, prefix: str, key: str = "osm_id") -> pd.DataFrame:
    frame = frame.copy()
    frame.columns = [c.strip() for c in frame.columns]
    return frame.rename(columns=lambda c: f"{prefix}_{c}" if c != key else c)

df_qtrhrly  = prefix_metrics(df_qtrhrly, "qtrhrly")
df_ffspeeds = prefix_metrics(df_ffspeeds, "ffspeeds")
df_hrlyvols = prefix_metrics(df_hrlyvols, "hrlyvols")

# --- Merge on osm_id ---
df_joined = df.copy()
for d in [df_qtrhrly, df_ffspeeds, df_hrlyvols]:
    df_joined = df_joined.merge(d, how="left", on="osm_id")

# --- Build aggregation: mean for numeric, first for non-numeric ---
# Try to coerce all non-key columns to numeric (to detect numeric-looking strings)
non_key_cols = [c for c in df_joined.columns if c != "osm_id"]

coerced = df_joined[non_key_cols].apply(pd.to_numeric, errors="coerce")
numeric_cols = [col for col in non_key_cols if coerced[col].notna().any()]  # at least some numeric values
non_numeric_cols = [c for c in non_key_cols if c not in numeric_cols]

agg_dict = {col: "mean" for col in numeric_cols}
agg_dict.update({col: "first" for col in non_numeric_cols})

# --- Group & aggregate ---
df_agg = (
    df_joined
    .groupby("osm_id", as_index=False)
    .agg(agg_dict)
)

# Optional: round numeric columns for neatness
if numeric_cols:
    df_agg[numeric_cols] = df_agg[numeric_cols].round(3)

# Inspect / Save
print("Aggregated shape:", df_agg.shape)
print(df_agg.head())

# df_agg.to_csv(r"C:\path\to\orlandoCROSS_Routes_aggregated_by_osm_id.csv", index=False)


df_agg.to_csv(
    r"C:\Users\Amy.Early\Documents\My Tableau Repository\Datasources\OrlandoCROSS\orlandoCROSS_Routes_joinosmld2.csv",
    index=False
)

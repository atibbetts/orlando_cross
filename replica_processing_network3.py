import pandas as pd

# --- Load base routes dataframe ---
df = pd.read_csv(
    r"C:\Users\Amy.Early\Documents\My Tableau Repository\Datasources\OrlandoCROSS\orlandoCROSS_Routes.csv",
    dtype={"networkLinkId": str}
)

# --- Load supplemental CSVs ---
df_mode = pd.read_csv(
    r"C:\Users\Amy.Early\Documents\My Tableau Repository\Datasources\OrlandoCROSS\network-link-volumes_fall-2024_orange_mode_csv\network-link-volumes_fall-2024_orange.csv",
    dtype={"networkLinkId": str}
)
df_hourstart = pd.read_csv(
    r"C:\Users\Amy.Early\Documents\My Tableau Repository\Datasources\OrlandoCROSS\network-link-volumes_fall-2024_orange_starthour_csv\network-link-volumes_fall-2024_orange.csv",
    dtype={"networkLinkId": str}
)
df_distance = pd.read_csv(
    r"C:\Users\Amy.Early\Documents\My Tableau Repository\Datasources\OrlandoCROSS\network-link-volumes_fall-2024_orange_distance_csv\network-link-volumes_fall-2024_orange.csv",
    dtype={"networkLinkId": str}
)
df_purpose = pd.read_csv(
    r"C:\Users\Amy.Early\Documents\My Tableau Repository\Datasources\OrlandoCROSS\network-link-volumes_fall-2024_orange_purpose_csv\network-link-volumes_fall-2024_orange.csv",
    dtype={"networkLinkId": str}
)

# --- Helper: rename metric columns to avoid collisions ---
def prefix_metrics(df, prefix, key="networkLinkId"):
    return df.rename(columns=lambda c: f"{prefix}_{c}" if c != key else c)

df_mode      = prefix_metrics(df_mode, "mode")
df_hourstart = prefix_metrics(df_hourstart, "hour")
df_distance  = prefix_metrics(df_distance, "dist")
df_purpose   = prefix_metrics(df_purpose, "purp")

# --- Merge everything on networkLinkId ---
df_joined = df.copy()
for d in [df_mode, df_hourstart, df_distance, df_purpose]:
    df_joined = df_joined.merge(d, how="left", on="networkLinkId")

print(df_joined.shape)
print(df_joined.head())

df_joined.to_csv(
    r"C:\Users\Amy.Early\Documents\My Tableau Repository\Datasources\OrlandoCROSS\orlandoCROSS_Routes_joinnld2.csv",
    index=False
)

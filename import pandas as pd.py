import pandas as pd

# 1. Load and inspect
df = pd.read_csv("netflix_titles.csv")
print(df.shape)
df.info()
print(df.isnull().sum())

raw_rows = len(df)

# 2. Clean column names (lowercase, no spaces)
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# 3. Remove duplicates
df = df.drop_duplicates()
df = df.drop_duplicates(subset=["title", "type", "release_year"])
print("Duplicates removed:", raw_rows - len(df))

# 4. Standardize text (trim spaces, consistent case)
text_cols = df.select_dtypes(include="object").columns
for c in text_cols:
    df[c] = df[c].str.strip()
df["type"] = df["type"].str.title()          # "movie" -> "Movie"

# 5. Handle missing values
df["director"] = df["director"].fillna("Unknown")
df["cast"]     = df["cast"].fillna("Unknown")
df["country"]  = df["country"].fillna("Unknown")
df["rating"]   = df["rating"].fillna("Not Rated")
df = df.dropna(subset=["date_added", "duration"])   # very few rows

# 6. Fix dates -> datetime, then display as dd-mm-yyyy
df["date_added"] = pd.to_datetime(df["date_added"], format="%B %d, %Y", errors="coerce")
df["year_added"] = df["date_added"].dt.year.astype("Int64")

# 7. Fix data types
df["release_year"] = df["release_year"].astype(int)
df[["duration_value", "duration_unit"]] = df["duration"].str.split(" ", n=1, expand=True)
df["duration_value"] = df["duration_value"].astype(int)
df = df.drop(columns="duration")

# 8. Final checks
print(df.isnull().sum())
df.info()

# 9. Export (dates as dd-mm-yyyy in the saved file)
df["date_added"] = df["date_added"].dt.strftime("%d-%m-%Y")
df.to_csv("netflix_cleaned.csv", index=False)
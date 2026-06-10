import pandas as pd
df = pd.read_csv(r"upcoming.csv")
print(df)
print(df["B_odds"].mean())
print(df["B_odds"].median())
print(df["B_odds"].std())
print(df["B_odds"].var())



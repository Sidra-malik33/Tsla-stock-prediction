import pandas as pd
from sklearn.metrics import r2_score

df = pd.read_csv("data/raw_data.csv", index_col=0)

df["Target"] = df["Close"].shift(-1)
df = df.dropna()

split_index = int(0.8 * len(df))

y_test = df["Target"][split_index:]
naive_pred = df["Close"][split_index:]

print("Naive R2:", r2_score(y_test, naive_pred))
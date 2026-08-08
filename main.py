import pandas as pd

df = pd.read_csv("test.csv")

math_rows = df[df["subject"] == "Math"]

print(math_rows)
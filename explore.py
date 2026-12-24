"""Step 1: look at the data.

Usage: python3 explore.py
"""
from data import load

train, test = load()
print("Train:", train.shape)
print("Test: ", test.shape)

print("\nLabel (0 = normal, 1 = attack), share of rows:")
print(train["label"].value_counts(normalize=True).round(3).to_string())

print("\nAttack types:")
print(train["attack_cat"].value_counts().to_string())

print("\nAverage values for normal and attack connections:")
print(train.groupby("label")[["dur", "sbytes", "dbytes", "sttl", "rate"]].mean().round(2))

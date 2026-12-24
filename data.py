"""Load the UNSW-NB15 train and test files."""
import pandas as pd

TRAIN_FILE = "UNSW_NB15_training-set.csv"
TEST_FILE = "UNSW_NB15_testing-set.csv"


def load():
    train = pd.read_csv(TRAIN_FILE, encoding="utf-8-sig")
    test = pd.read_csv(TEST_FILE, encoding="utf-8-sig")
    if len(train) < len(test):       # some copies have the two file names swapped
        train, test = test, train
    return train, test


def split_columns(df):
    """Return (features, label). id and attack_cat would give away the answer."""
    return df.drop(columns=["id", "attack_cat", "label"]), df["label"]

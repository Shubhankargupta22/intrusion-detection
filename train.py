"""Step 2: train the models, test them and save the results.

Usage: python3 train.py
"""
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from data import load, split_columns

TEXT = ["proto", "service", "state"]
TTL = ["sttl", "dttl", "ct_state_ttl"]


def build(model, X):
    """Text columns become 0/1 columns, numbers get the same scale, then the model.

    Text values seen fewer than 500 times share one "infrequent" column.
    """
    numbers = [c for c in X.columns if c not in TEXT]
    prepare = ColumnTransformer([
        ("text", OneHotEncoder(handle_unknown="infrequent_if_exist", min_frequency=500,
                               sparse_output=False), TEXT),
        ("numbers", StandardScaler(), numbers),
    ])
    return make_pipeline(prepare, model)


def random_forest():
    return RandomForestClassifier(n_estimators=100, min_samples_leaf=5, n_jobs=-1,
                                  random_state=42)


def score(name, y, predicted):
    tn, fp, fn, tp = confusion_matrix(y, predicted).ravel()
    precision, recall = tp / (tp + fp), tp / (tp + fn)
    return {
        "Model": name,
        "Accuracy": accuracy_score(y, predicted),
        "Precision": precision,              # of all alarms, how many were real
        "Recall": recall,                    # of all attacks, how many were caught
        "F1": 2 * precision * recall / (precision + recall),
        "False alarms": fp / (fp + tn),      # normal connections marked as attack
    }


def to_markdown(rows):
    header = list(rows[0])
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    for row in rows:
        cells = [v if isinstance(v, str) else f"{v:.1%}" for v in row.values()]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def main():
    train, test = load()
    X, y = split_columns(train)
    X_test, y_test = split_columns(test)

    print("1/4 Checking on 20% of the training file...")
    X_fit, X_val, y_fit, y_val = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42)
    forest = build(random_forest(), X).fit(X_fit, y_fit)
    rows = [score("Random Forest, held-out part of training file", y_val, forest.predict(X_val))]

    print("2/4 Training on the full training file...")
    models = {
        "Always says attack": DummyClassifier(strategy="constant", constant=1),
        "Logistic Regression": LogisticRegression(max_iter=1000),
        "Random Forest": random_forest(),
    }
    for name, model in models.items():
        fitted = build(model, X).fit(X, y)
        predicted = fitted.predict(X_test)
        rows.append(score(name + ", test file", y_test, predicted))
    forest, forest_predicted = fitted, predicted         # the last model in the loop

    print("3/4 Training again without the TTL columns...")
    no_ttl = build(random_forest(), X.drop(columns=TTL)).fit(X.drop(columns=TTL), y)
    rows.append(score("Random Forest without TTL, test file", y_test,
                      no_ttl.predict(X_test.drop(columns=TTL))))

    print("4/4 Saving results...")
    importance = pd.Series(forest[-1].feature_importances_,
                           index=forest[0].get_feature_names_out())
    importance.index = importance.index.str.split("__").str[1]
    top = [{"Feature": name, "Importance": value}
           for name, value in importance.nlargest(10).items()]

    attacks = test["label"] == 1
    caught = pd.Series(forest_predicted, index=test.index)[attacks].groupby(
        test["attack_cat"][attacks].str.strip())
    types = [{"Attack type": name, "Rows": str(len(group)), "Caught": group.mean()}
             for name, group in sorted(caught, key=lambda item: item[1].mean())]

    report = (f"# Results\n\n## Models\n\n{to_markdown(rows)}\n\n"
              f"## Attacks caught by the Random Forest, by type\n\n{to_markdown(types)}\n\n"
              f"## Top 10 features of the Random Forest\n\n{to_markdown(top)}\n")
    with open("RESULTS.md", "w", encoding="utf-8") as f:
        f.write(report)
    print("\n" + report)


if __name__ == "__main__":
    main()

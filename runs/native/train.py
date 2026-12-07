import argparse
import json
from itertools import product

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC


def main() -> None:
    parser = argparse.ArgumentParser(description="Train an RBF SVC on digits.")
    parser.add_argument("--C", type=float)
    parser.add_argument("--gamma", type=float)
    parser.add_argument("--grid", action="store_true")
    args = parser.parse_args()

    if args.grid:
        if args.C is not None or args.gamma is not None:
            parser.error("--grid cannot be combined with --C or --gamma")
        configurations = product((0.1, 1.0, 10.0), (0.01, 0.1, 1.0))
    else:
        if args.C is None or args.gamma is None:
            parser.error("provide both --C and --gamma, or use --grid")
        configurations = [(args.C, args.gamma)]

    X, y = load_digits(return_X_y=True)
    X_train, X_val, y_train, y_val = train_test_split(
        X / 16, y, test_size=0.20, random_state=42, stratify=y
    )
    n_val = len(y_val)
    rows = []
    for C, gamma in configurations:
        classifier = SVC(kernel="rbf", C=C, gamma=gamma)
        classifier.fit(X_train, y_train)
        correct = int((classifier.predict(X_val) == y_val).sum())
        row = {
            "C": C,
            "gamma": gamma,
            "correct": correct,
            "n_val": n_val,
            "accuracy": correct / n_val,
        }
        rows.append(row)
        print(json.dumps(row))

    if args.grid:
        best = min(rows, key=lambda row: (-row["accuracy"], row["C"], row["gamma"]))
        print(json.dumps({"best": best}))


if __name__ == "__main__":
    main()

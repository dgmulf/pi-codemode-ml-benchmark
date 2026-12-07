import argparse
import json
from itertools import product

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--C', type=float)
    parser.add_argument('--gamma', type=float)
    parser.add_argument('--grid', action='store_true')
    args = parser.parse_args()
    if args.grid:
        if args.C is not None or args.gamma is not None:
            parser.error('choose grid or a single fit')
        configs = product([0.1, 1, 10], [0.01, 0.1, 1])
    else:
        if args.C is None or args.gamma is None:
            parser.error('single fit needs --C and --gamma')
        configs = [(args.C, args.gamma)]
    X, y = load_digits(return_X_y=True)
    xt, xv, yt, yv = train_test_split(X / 16, y, test_size=.2, stratify=y, random_state=42)
    rows = []
    for C, gamma in configs:
        pred = SVC(C=C, gamma=gamma).fit(xt, yt).predict(xv)
        n = len(yv)
        correct = int((pred == yv).sum())
        row = dict(C=C, gamma=gamma, correct=correct, n_val=n, accuracy=correct/n)
        print(json.dumps(row))
        rows.append(row)
    if args.grid:
        print(json.dumps({'best': min(rows, key=lambda r: (-r['correct'], r['C'], r['gamma']))}))


if __name__ == '__main__':
    main()

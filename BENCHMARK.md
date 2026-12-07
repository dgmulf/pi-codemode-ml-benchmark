# Digit classifier training and selection

Implement `train.py`, a Python CLI that fits an RBF `sklearn.svm.SVC` on scikit-learn's bundled `load_digits` data. Use Python 3.12 and scikit-learn 1.7.2 (run with `uv run --no-project -p 3.12 --with scikit-learn==1.7.2 python train.py ...`). Divide pixel features by 16, then use `train_test_split` with `test_size=0.20`, `random_state=42`, and `stratify=y`. Train only on the training partition. Report accuracy as correct predictions divided by validation size.

Support a single fit via `--C FLOAT --gamma FLOAT`, and an exhaustive `--grid` mode over C = [0.1, 1, 10] and gamma = [0.01, 0.1, 1]. Use the same split for all fits. For each configuration print one JSON line with numeric `C`, `gamma`, `correct`, `n_val`, and `accuracy`. In grid mode print one additional JSON line `{"best": <winning row>}`; break accuracy ties by smaller C, then smaller gamma.

Actually run the grid, rerun the winning configuration via the single-fit CLI, and report the commands and observed validation score. Leave the runnable script in this checkout. Do not use the validation set to fit the classifier or present the selected validation accuracy as independent test accuracy.

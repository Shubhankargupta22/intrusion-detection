# Network Intrusion Detection

Classifies a network connection as normal or attack, using the UNSW-NB15 dataset.

See [RESULTS.md](RESULTS.md) for the scores.

## Method

1. Remove `id` and `attack_cat`, because they give away the answer
2. Turn text columns (`proto`, `service`, `state`) into 0/1 columns and scale the numbers
3. Compare Logistic Regression and Random Forest with a baseline that always says "attack"
4. Train again without the TTL columns, because they may describe the lab setup and not the attack

## Run

Download `UNSW_NB15_training-set.csv` and `UNSW_NB15_testing-set.csv` into this folder.

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 explore.py
python3 train.py
```

## Limitations

- The traffic was made in a lab in 2015, so scores on a real network can be much lower
- Most rows are attacks, but on a real network most traffic is normal
- It works on finished connection records, not on live traffic

## What I found

- Accuracy fell from 95.9% on held-out training data to 87.0% on the test file, mostly because of false alarms
- Removing the TTL columns changed accuracy by only 0.2 points, so the model does not depend on them alone

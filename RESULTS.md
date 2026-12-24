# Results

## Models

| Model | Accuracy | Precision | Recall | F1 | False alarms |
|---|---|---|---|---|---|
| Random Forest, held-out part of training file | 95.9% | 96.0% | 98.1% | 97.0% | 8.7% |
| Always says attack, test file | 55.1% | 55.1% | 100.0% | 71.0% | 100.0% |
| Logistic Regression, test file | 80.9% | 75.3% | 97.3% | 84.9% | 39.1% |
| Random Forest, test file | 87.0% | 81.5% | 98.9% | 89.3% | 27.6% |
| Random Forest without TTL, test file | 86.8% | 81.2% | 98.8% | 89.2% | 28.0% |

## Attacks caught by the Random Forest, by type

| Attack type | Rows | Caught |
|---|---|---|
| Fuzzers | 6062 | 92.4% |
| Shellcode | 378 | 99.5% |
| Exploits | 11132 | 99.6% |
| DoS | 4089 | 99.9% |
| Reconnaissance | 3496 | 99.9% |
| Analysis | 677 | 100.0% |
| Backdoor | 583 | 100.0% |
| Generic | 18871 | 100.0% |
| Worms | 44 | 100.0% |

## Top 10 features of the Random Forest

| Feature | Importance |
|---|---|
| ct_state_ttl | 12.3% |
| sttl | 10.1% |
| dload | 7.1% |
| dttl | 6.3% |
| rate | 5.6% |
| sload | 5.0% |
| ackdat | 3.7% |
| tcprtt | 3.4% |
| dmean | 3.1% |
| smean | 2.7% |

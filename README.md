# Credit Card Fraud Detection

Can we spot fraudulent credit card transactions without flagging too many legitimate customers? This project explores 1.3 million simulated transactions, compares a logistic regression with gradient boosting, and tests the better model on six months of unseen data.

**Result:** On unseen data, the final model caught **78.4% of fraud**, and **75.0% of the transactions it flagged were really fraud**. It wrongly flagged about 1 in 1,000 legitimate transactions.

## Data

The data is the [Credit Card Transactions Fraud Detection dataset](https://www.kaggle.com/datasets/kartik2112/fraud-detection) from Kaggle. It is **simulated**, and covers January 2019 to December 2020.

| File | Used for | Transactions | Fraud rate |
|---|---|---|---|
| `fraudTrain.csv`, earliest 80% | Training | 1,037,340 | 0.57% |
| `fraudTrain.csv`, latest 20% | Validation | 259,335 | 0.59% |
| `fraudTest.csv` | Final test | 555,719 | 0.39% |

## What I found

**Fraud happens at night.** About 85% of fraud takes place between 10 pm and 4 am, although only 24% of transactions do.

![Bar chart of fraud rate by hour of day, with high rates from 10 pm to 4 am](images/fraud_by_hour.png)

**The relationship between Fraud and Transaction Amount Depends on the Category.** The typical fraudulent online purchase is far larger than a legitimate one, but at gas stations it is smaller.

| Category | Median legitimate amount | Median fraudulent amount |
|---|---|---|
| Online shopping | $8.30 | $995.57 |
| Gas and transport | $62.93 | $10.64 |

**Fraud seems to come in bursts.** The median time since a card's last transaction is 1.4 hours for fraud, compared with 4.6 hours for legitimate transactions. Fraudulent transactions occur in sequence. 

City population and the distance from the cardholder's home to the merchant showed no clear pattern, so I left them out of the models.

## Models

I split the data by time, so the models were always scored on transactions that happened after the ones they learned from. I compared them using average precision (the area under the precision-recall curve). This is because the fraud rate is rare and a model that never flags anything would be over 99% accurate. The precision-recall curve shows the trade off between recall and precision.

| Model | Average precision (validation) |
|---|---|
| Random guessing | 0.006 |
| Logistic regression: amount, category, hour | 0.310 |
| + time since last transaction | 0.322 |
| + amount bands | 0.346 |
| + amount and category interaction | 0.735 |
| **Gradient boosting** | **0.889** |

The biggest improvement to the logistic regression came from letting the effect of amount differ by category. Gradient boosting finds patterns like this on its own. Up to 50% of Fraud caught, the logistic regression and gradient boosting show similar results, after 60% the gradient boosting pulls away. 

![Precision-recall curves showing gradient boosting above logistic regression](images/precision_recall.png)

## Final test

I set a goal of catching 80% of fraud, chose the matching cutoff on the validation data, and applied the same model and cutoff to the test file.

| | Validation | Final test |
|---|---|---|
| Average precision | 0.889 | 0.847 |
| Fraud caught (recall) | 80.0% | 78.4% |
| Flags that were really fraud (precision) | 82.3% | 75.0% |
| Legitimate transactions wrongly flagged | 0.10% | 0.10% |

In the test data, the model caught 1,681 of 2,145 frauds, with 560 false alarms among 553,574 legitimate transactions. Precision fell mainly because fraud was rarer in the test period, not because the model wrongly flagged legitimate transactions more often.

## Limitations

- **The data is simulated.** Some patterns, such as the sharp jump in fraud at exactly 10 pm, are probably cleaner than in real life, so I would expect lower performance on real transactions.
- **The 80% goal is an assumption.** In practice, it would depend on the cost of missed fraud compared with the cost of false alarms.
- **The model's scores are not probabilities.** They rank transactions by risk, because the model gives extra weight to the rare fraud cases.

## Files

| File | Purpose |
|---|---|
| [`0. investigate_data.ipynb`](0.%20investigate_data.ipynb) | Explores the data and looks for fraud patterns |
| [`1. fraud_detection.ipynb`](1.%20fraud_detection.ipynb) | Builds and compares the models, then chooses the cutoff |
| [`2. test_model.ipynb`](2.%20test_model.ipynb) | Runs the final test on unseen data |
| `_freqs_and_means.py`, `_chart_style.py`, `_model_report.py` | Helper functions shared by the notebooks |
| `fraud_model.joblib` | The saved final model and cutoff |

## How to run it

I used Python 3.15.

```bash
git clone https://github.com/hannahherzog/credit-card-fraud-detection.git
cd credit-card-fraud-detection
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Then open the notebooks in VS Code or Jupyter, choose `.venv` as the kernel, and run them in order. The data downloads automatically the first time.

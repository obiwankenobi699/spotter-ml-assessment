# Spotter ML Engineer assessment

Working repo for the Spotter Machine Learning Engineer assessment (freight rate prediction). It holds the files Spotter supplied, unchanged, plus a place for the solution code.

## Contents

| Path | What it is |
| --- | --- |
| `data/train-test.csv` | Labelled development data, 48,000 loads (`posted_rate` is the target) |
| `data/validation.csv` | The 12,000 loads that need final predictions |
| `data/validation-predictions-template.csv` | Template with those 12,000 `load_id` values |
| `data/december-chart-inputs.csv` | The 31 fixed December rows for the required chart |
| `score.py` | Spotter's scorer: validates both submission files and writes `scorer_results/candidate_december.png` |
| `requirements.txt` | Scorer dependencies (matplotlib, numpy, pandas) |
| `freight-rate-ml-assessment-1-.pdf` | The assessment instructions |
| `assessment-readme.md` | The readme that came with the assessment, unchanged |

## Run the scorer

```bash
python -m pip install -r requirements.txt
python score.py --predictions validation_predictions.csv --december-predictions data/december-chart-inputs.csv
```

- `validation_predictions.csv` is the completed copy of `data/validation-predictions-template.csv`: exactly the columns `load_id,predicted_rate` and 12,000 rows.
- `data/december-chart-inputs.csv` is the same file with its `predicted_rate` column filled in for all 31 days.
- The chart is written to `scorer_results/candidate_december.png`. The output directory can be changed with `--output-dir`.

Python 3.9 or newer.

The supplied readme refers to `data/train_test.csv` and `data/validation_predictions_template.csv`. The files as delivered are named `train-test.csv` and `validation-predictions-template.csv`; the commands above use the delivered names.

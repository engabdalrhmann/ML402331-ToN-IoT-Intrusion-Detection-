# IoT Network Intrusion Detection Using Machine Learning

**Course:** ML402331  
**Phase:** 2  
**Student:** Abdalrhman Al Mallad  
**University ID:** 2410069

## Project Overview
Supervised binary classification of ToN_IoT network traffic: `label` (0 = Normal, 1 = Attack). Phase 2 establishes a Logistic Regression baseline and evaluates it using accuracy, precision, recall, F1-score, confusion matrix, five-fold cross-validation, and an L1/L2 comparison.

## Dataset
The working dataset contains 1,000,000 records and 46 columns and belongs to the ToN_IoT Network Dataset published by UNSW:
https://research.unsw.edu.au/projects/toniot-datasets

The raw CSV is approximately 140 MB and is intentionally not stored in this repository. Download it from the official source and save it as `Network_dataset_1.csv`.

## Files Currently in This Repository
- `CSV_Stream_Simulator_EN.py` – batch-based CSV stream simulator.
- `requirements.txt` – Python dependencies.

Add the Phase 2 Jupyter notebook and PDF report to the repository before sharing this as the complete project submission.

## Setup
Use Python 3.10+ and install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Notebook
Open `Phase2_Notebook_EN.ipynb` in Jupyter Notebook or VS Code, update the dataset path if needed, and run the cells in order. The final export cell creates `model_bundle.joblib`.

## Run the CSV Stream Simulator
Keep `CSV_Stream_Simulator_EN.py`, `Network_dataset_1.csv`, and the generated `model_bundle.joblib` in the same folder, then run:

```bash
python CSV_Stream_Simulator_EN.py --csv "Network_dataset_1.csv" --batch-size 1000
```

The simulator reads the CSV in batches. Its full-dataset output is a demonstration of batch processing, not an independent test-set evaluation, because the dataset includes records used during model development.

## Main Test Results
The Logistic Regression baseline achieved approximately:
- Accuracy: 99.71%
- Precision: 99.88%
- Recall: 99.76%
- F1-score: 99.82%

The held-out test set is the primary evaluation. Cross-validation and the stream simulator are reported separately in the project report.

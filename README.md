# IoT Network Intrusion Detection Using Machine Learning

**Phase:** 2  
**Student:** Abdalrhman Al Mallad  
**University ID:** 2410069

## Project Overview
This project applies supervised binary classification to ToN_IoT network traffic. The target is `label` (0 = Normal, 1 = Attack). Phase 2 establishes a Logistic Regression baseline and evaluates it using accuracy, precision, recall, F1-score, confusion matrix, and five-fold cross-validation.

## Dataset
The project uses `Network_dataset_1.csv`, containing 1,000,000 records and 46 columns. The dataset is from the ToN_IoT Network Dataset published by UNSW:
https://research.unsw.edu.au/projects/toniot-datasets

## Phase 2 Files
- `Phase2_Report_Abdalrhman_Al_Mallad.pdf` – progress report.
- `Phase2_Notebook_EN.ipynb` – analysis, preprocessing, baseline model, evaluation, and cross-validation.
- `CSV_Stream_Simulator_EN.py` – batch-based CSV stream simulator.
- `Network_dataset_1.csv` – dataset (download separately if not included).

## Run the Notebook
Open the notebook in Jupyter Notebook or VS Code and run all cells in order. Run the final export cell to create `model_bundle.joblib`.

## Run the Simulator
Install dependencies:
```bash
pip install pandas numpy scikit-learn joblib
```

Place `CSV_Stream_Simulator_EN.py`, `Network_dataset_1.csv`, and the generated `model_bundle.joblib` in the same folder, then run:
```bash
python CSV_Stream_Simulator_EN.py --csv "Network_dataset_1.csv" --batch-size 1000
```

The simulator processes records in batches of 1,000 by default. The CSV file is large; it may be better to download it from the official dataset source rather than store it in GitHub.

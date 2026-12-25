# Student Pass/Fail Predictor

A small Streamlit app that uses a logistic regression model. See [MODEL_REPORT.md](MODEL_REPORT.md) for metrics and limits.

## Run it

    pip install -r requirements.txt
    python train.py
    streamlit run app.py

To use your own data, add `student_data.csv` (numeric columns plus `passed` as 0 or 1) before running `train.py`. Without it, made-up data is used.

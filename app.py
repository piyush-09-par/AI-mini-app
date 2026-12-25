import joblib
import pandas as pd
import streamlit as st

bundle = joblib.load("model.joblib")
model, ranges = bundle["model"], bundle["ranges"]

st.title("Student Pass/Fail Predictor")
st.info(
    "A learning demo only. It estimates a result from a few numbers and can be wrong. "
    "Do not use it to make decisions about real students. See MODEL_REPORT.md."
)
st.caption(f"Trained on: {bundle['source']}")

values = {
    name: st.slider(name.replace("_", " ").title(), low, high, mid)
    for name, (low, high, mid) in ranges.items()
}

if st.button("Predict"):
    prob = model.predict_proba(pd.DataFrame([values]))[0, 1]
    (st.success if prob >= 0.5 else st.warning)("Likely to pass" if prob >= 0.5 else "Likely to fail")
    st.write(f"Estimated chance of passing: {prob:.0%}")

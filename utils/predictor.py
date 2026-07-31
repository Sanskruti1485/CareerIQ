import joblib
import numpy as np

# Load model
model = joblib.load("models/classifier.pkl")

# Load TF-IDF
tfidf = joblib.load("models/tfidf.pkl")


def predict_role(resume_text):

    vector = tfidf.transform([resume_text])

    prediction = model.predict(vector)[0]

    # Confidence Score
    if hasattr(model, "predict_proba"):

        confidence = np.max(model.predict_proba(vector)) * 100

    else:

        confidence = 100

    return prediction, round(confidence, 2)
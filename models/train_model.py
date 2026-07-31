import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# ----------------------------------------
# Load Dataset
# ----------------------------------------
df = pd.read_csv("data/resume_dataset.csv")

print(df.head())

# ----------------------------------------
# Rename columns if necessary
# ----------------------------------------
df.columns = ["Category", "Resume"]

# ----------------------------------------
# Features & Labels
# ----------------------------------------
X = df["Resume"]
y = df["Category"]

# ----------------------------------------
# TF-IDF Vectorizer
# ----------------------------------------
tfidf = TfidfVectorizer(
    stop_words="english",
    max_features=5000
)

X_vector = tfidf.fit_transform(X)

# ----------------------------------------
# Train Logistic Regression
# ----------------------------------------
model = LogisticRegression(max_iter=1000)

model.fit(X_vector, y)

# ----------------------------------------
# Save Model
# ----------------------------------------
joblib.dump(model, "models/classifier.pkl")
joblib.dump(tfidf, "models/tfidf.pkl")

print("✅ Model Trained Successfully!")
import pandas as pd
import joblib

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier

data = pd.read_csv("dataset/tickets.csv")

X = data["Ticket"]
y = data["Category"]

model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", RandomForestClassifier(random_state=42))
])

model.fit(X, y)

joblib.dump(model, "model/ticket_model.pkl")

print("Model trained successfully!")
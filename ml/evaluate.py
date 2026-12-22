import joblib
import pandas as pd
from sklearn.metrics import classification_report

model=joblib.load("models/spam_model.joblib")
vec=joblib.load("models/vectorizer.joblib")

df=pd.read_csv("dataset/indian_messages.csv")

numbers=vec.transform(df["message"])
predictions=model.predict(numbers)
print(classification_report(df["label"], predictions))
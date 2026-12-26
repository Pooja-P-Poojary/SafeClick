from app.analyzers.analyzer_v2 import analyze_message, find_links
from fastapi import FastAPI
import joblib
from pathlib import Path 

app =FastAPI()
@app.get("/")
def home():
    return{"message":"Hello from SafeClick"}

@app.get("/hello")
def hello(name: str):
    return{"greeting":"Hi"+name}

@app.get("/analyze")
def analyze(message: str):
    warnings=analyze_message(message)
    links=find_links(message)

    numbers=vec.transform([message])
    probabilities=model.predict_proba(numbers)
    spam_probability=probabilities[0][1]

    return{"warnings":warnings, "links":links, "spam_probability": round(float(spam_probability),2)}

MODEL_DIR = Path(__file__).parent.parent/"models"
model=joblib.load(MODEL_DIR/"spam_model_v2.joblib")
vec=joblib.load(MODEL_DIR/"vectorizer_v2.joblib")


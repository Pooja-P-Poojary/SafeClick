from app.analyzers.analyzer_v2 import analyze_message, find_links
from fastapi import FastAPI
import joblib
from pathlib import Path 
from fastapi.middleware.cors import CORSMiddleware

app =FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
def home():
    return{"message":"Hello from SafeClick"}

@app.get("/hello")
def hello(name: str):
    return{"greeting":"Hi"+name}

def get_risk_level(spam_probability,warnings,links):
    if spam_probability>=0.80:
        return "high"
    elif spam_probability>=0.50 or warnings or links:
        return "medium"
    else: 
        return "low"

def get_reasons(spam_probability,warnings,links):
    reasons =[]
    if warnings:
        reasons.append("Uses urgent words or sensitive words")
    if links:
        reasons.append("Contains a link")
    if spam_probability>=0.5:
        reasons.append("The wording is similar to scam messages that the model has learned from")
    if not reasons:
        reasons.append("No obvious warning signs found. This does not guarantee the message is safe.")
    
    return reasons
    

@app.get("/analyze")
def analyze(message: str):
    warnings=analyze_message(message)
    links=find_links(message)

    numbers=vec.transform([message])
    probabilities=model.predict_proba(numbers)
    spam_probability=probabilities[0][1]
    risk= get_risk_level(spam_probability,warnings,links)
    reasons=get_reasons(spam_probability, warnings,links)

    return{"warnings":warnings, "links":links, "spam_probability": round(float(spam_probability),2),
     "risk":risk, "reasons":reasons}

MODEL_DIR = Path(__file__).parent.parent/"models"
model=joblib.load(MODEL_DIR/"spam_model_v2.joblib")
vec=joblib.load(MODEL_DIR/"vectorizer_v2.joblib")


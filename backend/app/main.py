from app.analyzers.analyzer_v2 import analyze_message, find_links
from fastapi import FastAPI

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
    return{"warnings":warnings, "links":links}
import joblib

model=joblib.load("models/spam_model_v2.joblib")
vec=joblib.load("models/vectorizer_v2.joblib")

text="Dear Customer, your SBI Account will be blocked today. Update KYC now at bit.ly/sbi-kyc"
numbers=vec.transform([text])
print(model.predict(numbers))

print(model.classes_)
print(model.predict_proba(numbers))
import pandas as pd 
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

indian=pd.read_csv("dataset/indian_messages.csv")

indian_train,indian_test = train_test_split(indian, test_size=0.5, stratify=indian["label"], random_state=42)

print(indian_train["label"].value_counts())
print(indian_test["label"].value_counts())

df = pd.read_csv("dataset/spam.csv", encoding="latin-1")

df= df[["v1","v2"]]
df.columns=["label", "message"]

train_df=pd.concat([indian_train,df],ignore_index=True)
print(train_df.shape)

weights=[10]*len(indian_train)+[1]*len(df)
print(len(weights))

vec = TfidfVectorizer()
x_train = vec.fit_transform(train_df["message"])
x_test = vec.transform(indian_test["message"])
print(x_train.shape)
print(x_test.shape)

model=LogisticRegression(class_weight="balanced")
model.fit(x_train,train_df["label"])
predictions=model.predict(x_test)
print(classification_report(indian_test["label"],predictions))

model2=LogisticRegression(class_weight="balanced")
model2.fit(x_train,train_df["label"],sample_weight=weights)
predictions2=model2.predict(x_test)
print(classification_report(indian_test["label"],predictions2))

joblib.dump(model2,"models/spam_model_v2.joblib")
joblib.dump(vec,"models/vectorizer_v2.joblib")

model=joblib.load("models/spam_model.joblib")
vec=joblib.load("models/vectorizer.joblib")

old_numbers=vec.transform(indian_test["message"])
old_predictions=model.predict(old_numbers)
print(classification_report(indian_test["label"], old_predictions))
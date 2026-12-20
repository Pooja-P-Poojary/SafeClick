import pandas as pd 
from sklearn.model_selection import train_test_split
df = pd.read_csv("dataset/spam.csv", encoding="latin-1")
print(df.head())
print(df.shape)

df= df[["v1","v2"]]
df.columns=["label", "message"]
print(df["label"].value_counts())

n_train,n_test, a_train, a_test = train_test_split(df["message"],df["label"], test_size=0.2)
print(len(n_train),len(n_test))
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score
import pickle


data = pd.read_csv("malicious_phish.csv")
data =data[["url","type"]]
data["type"] = data["type"].replace({
    "benign" :0,
    "phishing": 1,
    "malware":1,
    "defacement":1,
})

data["type"] = data["type"].astype(int)

x = data["url"]
y = data["type"]

cv = CountVectorizer()
x = cv.fit_transform(x)

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)

model =MultinomialNB()
model.fit(x_train,y_train)

y_pred = model.predict(x_test)
print("Accuracy : ",accuracy_score(y_test,y_pred))

pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(cv, open("vectorizer.pkl", "wb"))

print("Model saved successfully")
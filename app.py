import streamlit as st
import pickle

st.write("app started")
model=pickle.load(open("model.pkl","rb"))
st.write("model started")
cv = pickle.load(open("vectorizer.pkl","rb"))
st.write("vertor started")

st.title("Ai-phishing url detector ")
url=st.text_input("Enter website url :")

if st.button("check"):
    data = cv.transform([url])
    prediction = model.predict(data)[0]

    if prediction==0:
        st.success("Website is safe")
    else:
        st.error("Phishing site is detected")
    
    print(data["type"].value_counts())
import streamlit as st
import pickle
import nltk
import re
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)

with open("Phishing.pkl", "rb") as f:
    model = pickle.load(f)

st.title("Phishing Email Detection")

email = st.text_input("Enter Email Text")

def clean_text(text):
    text = re.sub("[^A-Za-z\s]", " ", text)
    text = text.lower()
    tokens = nltk.word_tokenize(text)
    stop_words = set(stopwords.words("english"))
    tokens = [w for w in tokens if w not in stop_words]
    lemmatizer = WordNetLemmatizer()
    tokens = [lemmatizer.lemmatize(w) for w in tokens]
    return " ".join(tokens)

if st.button("Predict"):
    if email.strip() == "":
        st.warning("Please type an Email Text first.")
    else:
        cleaned = clean_text(email)
        result = model.predict([cleaned])[0]

        if result == 'Safe Email':
            st.success("The Email is classified as Safe Email")
        else:
            st.error("The Email is classified as Phishing Email")
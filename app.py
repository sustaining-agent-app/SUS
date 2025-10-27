
import streamlit as st
import pandas as pd
import pickle
from sklearn.metrics.pairwise import cosine_similarity

# Load the trained semantic model and data
with open("semantic_model.pkl", "rb") as f:
    vectorizer, tfidf_matrix, df = pickle.load(f)

st.title("AI Agent for Sustaining Request Management")

query = st.text_input("Enter your sustaining query:")

if st.button("Submit"):
    if query:
        query_vec = vectorizer.transform([query])
        similarities = cosine_similarity(query_vec, tfidf_matrix).flatten()
        top_index = similarities.argmax()
        result = df.iloc[top_index]

        st.subheader("Most Relevant Match from Dataset")
        st.write(result)
    else:
        st.warning("Please enter a query.")

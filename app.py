
import streamlit as st
import joblib

st.set_page_config(
    page_title="Movie Sentiment Analyzer",
    page_icon="🎬",
    layout="centered"
)

@st.cache_resource
def load_model():
    return joblib.load("sentiment_model.pkl")

model = load_model()

st.title("🎬 AI Movie Review Sentiment Analyzer")
st.caption("Discover the sentiment behind every movie review.")

review = st.text_area(
    "Write your movie review",
    placeholder="Share your thoughts about the movie..."
)

if st.button("Analyze Sentiment"):
    if review.strip():
        prediction = model.predict([review])[0]

        st.subheader("Analysis Result")

        if prediction == "positive":
            st.success("Positive Sentiment 💙")
        elif prediction == "negative":
            st.error("Negative Sentiment")
        else:
            st.info("Neutral Sentiment")

        st.write("Predicted sentiment:", prediction.title())
    else:
        st.warning("Please enter a review first.")

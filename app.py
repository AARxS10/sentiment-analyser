from textblob import TextBlob
import streamlit as st

st.title("AAR app")
user_input=st.text_input("Enter your text","Default Value")
blob=TextBlob(user_input)

if blob.sentiment.polarity <0:
    st.write("negative")
elif blob.sentiment.polarity >0:
    st.write("positive")
else:
    st.write("neutral")

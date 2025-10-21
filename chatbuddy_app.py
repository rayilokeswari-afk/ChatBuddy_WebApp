# chatbuddy_app.py

import streamlit as st
import random
from textblob import TextBlob
from fuzzywuzzy import fuzz

# ----------------------------
# Joke Setup
# ----------------------------
jokes_list = [
    "Why was the math book sad? Because it had too many problems! 🤓",
    "Why did the computer go to the doctor? Because it caught a virus! 😄",
    "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
    "I told my computer I needed a break, and it said 'No problem, I’ll go to sleep.' 😂",
    "Why did the programmer quit his job? He didn't get arrays. 😅",
    "Why did the smartphone go to school? It wanted to be smarter! 📱",
    "Why did the computer get cold? Because it left its Windows open! 🥶",
    "Why did the computer show up at work late? It had a hard drive! 💻"
]

def tell_joke():
    return random.choice(jokes_list)

def tell_multiple_jokes(n=5):
    n = min(n, len(jokes_list))
    return "\n".join(random.sample(jokes_list, n))

# ----------------------------
# Support / FAQ Setup
# ----------------------------
support_intents = {
    "login_issue": ["can't log in", "login problem", "forgot password", "cannot access account"],
    "order_status": ["order not arrived", "track my order", "where is my order"],
    "app_issue": ["app not working", "crash", "error", "site not loading"]
}

def normalize_text(text):
    return text.lower().strip()

def classify_support(user_input):
    user_input_norm = normalize_text(user_input)
    for intent, phrases in support_intents.items():
        for phrase in phrases:
            # fuzzy matching for typos
            if fuzz.token_set_ratio(user_input_norm, phrase) > 60:
                return intent
    return None

def support_response(intent):
    if intent == "login_issue":
        return "Please reset your password using the 'Forgot Password' link."
    elif intent == "order_status":
        return "Can you provide your order ID? I will check the status."
    elif intent == "app_issue":
        return "Try reinstalling the app and clearing cache. If it still fails, contact support."
    else:
        return None

# ----------------------------
# Sentiment / Emotion Setup
# ----------------------------
emotion_keywords = {
    "joy": ["happy", "joy", "excited", "glad", "exited", "excited!"],
    "frustration": ["frustrated", "frustated", "angry", "upset", "bored", "tired", "nervous", "tierd"]
}

def sentiment_response(user_input):
    analysis = TextBlob(user_input)
    polarity = analysis.sentiment.polarity
    if polarity < -0.1:
        return "I understand this might be frustrating. Let me help you."
    elif polarity > 0.1:
        return "That's great! How can I help further?"
    else:
        return "Thanks for letting me know. How can I assist you?"

def emotion_response(user_input):
    user_input_norm = normalize_text(user_input)
    for emotion, keywords in emotion_keywords.items():
        for word in keywords:
            if fuzz.token_set_ratio(user_input_norm, word) > 70:
                if emotion == "joy":
                    return "That's wonderful! Keep smiling! 😊"
                elif emotion == "frustration":
                    return "Take a deep breath. Everything will be okay!"
    return None

# ----------------------------
# ChatBuddy Response
# ----------------------------
def chatbuddy_response(user_input):
    user_input_norm = normalize_text(user_input)

    # ---- Greetings ----
    greetings = ["hi", "hello", "hey", "good morning", "good afternoon", "good evening"]
    if any(word in user_input_norm for word in greetings):
        return "Hi there! How can I assist you?"

    # ---- Creator Info ----
    creator_phrases = ["who made you", "who created you", "who makes you"]
    if any(phrase in user_input_norm for phrase in creator_phrases):
        return "I was created by a CSBS student team as part of a real-time chatbot project."

    # ---- Joke Handling ----
    joke_keywords = ["joke", "funny", "tell me a joke", "another", "more"]
    if any(word in user_input_norm for word in joke_keywords):
        if "10" in user_input_norm:
            return tell_multiple_jokes(10)
        else:
            return tell_joke()

    # ---- Support Handling ----
    intent = classify_support(user_input)
    if intent:
        return support_response(intent)

    # ---- Emotion Handling ----
    emotion_reply = emotion_response(user_input)
    if emotion_reply:
        return emotion_reply

    # ---- Sentiment Handling ----
    sentiment_reply = sentiment_response(user_input)
    if sentiment_reply:
        return sentiment_reply

    # ---- Default ----
    return "Sorry, I didn't understand that. Can you rephrase?"

# ----------------------------
# Streamlit Web App
# ----------------------------
st.title("ChatBuddy Web App")

# Chat messages container
if 'messages' not in st.session_state:
    st.session_state.messages = []

# User input
user_input = st.text_input("You:")

if st.button("Send") and user_input:
    response = chatbuddy_response(user_input)
    st.session_state.messages.append(("You", user_input))
    st.session_state.messages.append(("ChatBuddy", response))

# Display chat history
for sender, message in st.session_state.messages:
    st.write(f"**{sender}:** {message}")

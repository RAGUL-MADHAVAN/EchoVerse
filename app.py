# app.py

import streamlit as st
import os
from utils.rewrite_model import rewrite_text
from utils.tts_model import text_to_speech

# --- Page Config ---
st.set_page_config(page_title="EchoVerse", page_icon="🎧", layout="wide")
st.title("🎧 EchoVerse - AI Audiobook Text Rewriter")
st.write("Upload a text file or paste text to rewrite it in a different tone. (Offline AI)")

# --- Upload or Input Text ---
uploaded_file = st.file_uploader("Upload a .txt file", type=["txt"])
text_input = st.text_area("Or paste your text here:")

text = ""
if uploaded_file is not None:
    text = uploaded_file.read().decode("utf-8")
elif text_input.strip() != "":
    text = text_input.strip()

# --- Tone Selection ---
tone = st.selectbox("Choose the tone for rewriting:", ["Neutral", "Suspenseful", "Inspiring"])

# --- Rewrite Button ---
if st.button("Rewrite Text"):
    if text == "":
        st.warning("Please upload or enter some text first.")
    else:
        with st.spinner("Rewriting text..."):
            rewritten = rewrite_text(text, tone=tone)

        # Check if rewritten text is valid
        if not rewritten or rewritten.strip() == "":
            st.error("Rewritten text is empty. Cannot generate audio.")
        else:
            st.success("Text rewritten successfully!")

            # --- Display Original & Rewritten Text ---
            st.subheader("Original Text")
            st.write(text)
            st.subheader(f"Rewritten Text ({tone})")
            st.write(rewritten)

            # --- Save rewritten text for download ---
            os.makedirs("uploads", exist_ok=True)
            text_path = os.path.join("uploads", "rewritten_text.txt")
            with open(text_path, "w", encoding="utf-8") as f:
                f.write(rewritten)

            # --- Generate Audio ---
            os.makedirs("audio", exist_ok=True)
            audio_path = os.path.join("audio", "rewritten_audio.wav")
            with st.spinner("Generating audio..."):
                text_to_speech(rewritten, output_file=audio_path)

            # --- Listen & Download ---
            st.subheader("Listen to Rewritten Text")
            with open(audio_path, "rb") as f:
                audio_bytes = f.read()
            st.audio(audio_bytes, format="audio/wav")

            # --- Download Buttons ---
            st.download_button("Download Rewritten Text", rewritten, file_name="rewritten_text.txt")
            st.download_button("Download Audio", audio_bytes, file_name="rewritten_audio.wav")

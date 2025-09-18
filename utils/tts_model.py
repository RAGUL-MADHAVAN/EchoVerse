# utils/tts_model.py

import pyttsx3
import os

def text_to_speech(text, output_file="audio/output.wav"):
    """
    Converts text to speech and saves it as a WAV file locally.
    Uses pyttsx3 (offline, cross-platform TTS engine).
    
    Args:
        text (str): Text to convert to audio.
        output_file (str): Path to save the audio file.
    """
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    engine = pyttsx3.init()
    # Optional: Set voice properties
    engine.setProperty('rate', 150)  # Speed
    engine.setProperty('volume', 1.0)  # Volume
    
    # Save audio to file
    engine.save_to_file(text, output_file)
    engine.runAndWait()
    
    return output_file

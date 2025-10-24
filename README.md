# 🎧 EchoVerse - AI Audiobook Text Rewriter

EchoVerse is an offline AI-powered text rewriter and text-to-speech converter. It allows you to transform text into different tones (Neutral, Suspenseful, Inspiring) and generate audio versions of the rewritten content.

## ✨ Features

- **Text Rewriting**: Transform text into different tones using IBM Granite 3.0 1B AI model
- **Offline Processing**: All AI processing happens locally - no internet required after setup
- **Multiple Tone Options**: Choose from Neutral, Suspenseful, or Inspiring tones
- **Text-to-Speech**: Convert rewritten text to audio using pyttsx3
- **Easy Upload**: Upload `.txt` files or paste text directly
- **Download Options**: Download both rewritten text and generated audio files
- **User-Friendly Interface**: Clean Streamlit-based web interface

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/EchoVerse.git
   cd EchoVerse
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install streamlit transformers torch pyttsx3
   ```

4. **Download the Granite AI Model**
   
   The application uses IBM's Granite 3.0 1B model. You can download it using:
   ```bash
   python download_granite_model.py
   ```
   
   Or manually download from Hugging Face:
   - Model: `ibm-granite/granite-3.0-1B-A400M-Instruct`
   - Save to: `./models/granite-1b/`

## 🎯 Usage

1. **Start the application**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser**
   - Streamlit will automatically open your default browser
   - If not, navigate to `http://localhost:8501`

3. **Rewrite your text**
   - Upload a `.txt` file or paste text directly
   - Select your desired tone (Neutral, Suspenseful, or Inspiring)
   - Click "Rewrite Text"
   - Listen to the generated audio or download the results

## 📁 Project Structure

```
EchoVerse/
│
├── app.py                      # Main Streamlit application
├── download_granite_model.py   # Script to download AI model
├── requirements.txt            # Project dependencies
├── .gitignore                  # Git ignore file
│
├── utils/
│   ├── rewrite_model.py        # Text rewriting logic using Granite
│   └── tts_model.py            # Text-to-speech conversion
│
├── models/                     # AI models (gitignored)
│   └── granite-1b/
│
├── audio/                      # Generated audio files
└── uploads/                    # Temporary text files
```

## 🛠️ Technologies Used

- **[Streamlit](https://streamlit.io/)**: Web interface framework
- **[IBM Granite 3.0](https://huggingface.co/ibm-granite)**: AI model for text rewriting
- **[Transformers](https://huggingface.co/transformers/)**: Hugging Face library for AI models
- **[pyttsx3](https://pyttsx3.readthedocs.io/)**: Offline text-to-speech engine
- **[PyTorch](https://pytorch.org/)**: Deep learning framework

## 📝 How It Works

1. **Text Input**: Users provide text via file upload or direct input
2. **Tone Selection**: Choose the desired tone for rewriting
3. **AI Rewriting**: The Granite 3.0 1B model rewrites the text while preserving meaning
4. **Audio Generation**: pyttsx3 converts the rewritten text to speech
5. **Output**: Users can preview, listen to, and download both text and audio

## 🎨 Tone Options

- **Neutral**: Clean, straightforward rewrite
- **Suspenseful**: Adds tension and intrigue
- **Inspiring**: Motivational and uplifting tone

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## 👤 Author

**Ragul Madhavan**

## 🙏 Acknowledgments

- IBM for the Granite AI model
- Hugging Face for the Transformers library
- Streamlit for the amazing web framework

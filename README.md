# 🎙️ AURA: Advanced Universal Response Assistant

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B)
![Gemini](https://img.shields.io/badge/Google-GenAI-4285F4)
![License](https://img.shields.io/badge/License-MIT-green)

AURA is an intelligent, voice-activated Agentic AI Assistant built with Python. It accepts voice input via microphone or audio file uploads, transcribes the speech, extracts structured information (dates, times, emails, intents), generates context-aware intelligent responses using Google Gemini AI, and converses back using Text-to-Speech (TTS).

---

## 🌟 Core Features
- **Multi-Modal Input**: Capture audio via microphone or upload `.mp3` / `.wav` files.
- **Voice-to-Text Processing**: Utilizes Google's SpeechRecognition API for accurate transcription.
- **Data Extraction & Regex**: Extracts entities like emails, phone numbers, dates, and greetings from unstructured transcripts.
- **Agentic Intent Routing**: Automatically classifies the user's intent (e.g., `show_tasks`, `save_note`, `summarize`) and dynamically adjusts the AI's system prompt to match the context.
- **GenAI Integration**: Powered by the state-of-the-art `google-genai` SDK to generate intelligent, conversational responses.
- **Text-to-Voice Output**: Generates a playback-ready `.mp3` using Google Text-to-Speech (`gTTS`) embedded directly into the UI.
- **Persistent Storage**: Automatically logs all interactions (Timestamp, User Transcript, Intent, AI Response) into a structured CSV file for analytics.

---

## 🏗️ Architecture & Workflow

AURA follows a modular, pipeline-driven architecture designed for scalability and clear separation of concerns.

1. **Input Stage (`VoiceInput`)**: Audio is ingested (Mic or File). If `.mp3`, it is converted to `.wav` via `imageio-ffmpeg` subprocesses safely in the background. Audio is transcribed to text.
2. **Processing Stage (`TextProcessor`)**: The transcript is parsed using RegEx to extract metadata. Keywords trigger an intent classification.
3. **AI Stage (`LLMHandler`)**: The transcript and intent are passed to the Gemini AI. The system dynamically injects system prompts to alter the AI's behavior based on the intent.
4. **Output Stage (`VoiceOutput`)**: The LLM's text response is converted back into speech via `gTTS`.
5. **Persistence Stage (`StorageManager`)**: The entire interaction turn is appended to a Pandas-managed CSV file. If the intent requires context (like `show_tasks`), previous CSV rows are dynamically queried and injected into the AI's prompt!

---

## 📂 Repository Structure

```text
AURA/
├── app.py                     # Main Streamlit web application & UI logic
├── requirements.txt           # Project dependencies
├── README.md                  # Project documentation
├── data/
│   └── conversation_log.csv   # Persistent database of interactions
└── core/
    ├── __init__.py
    ├── llm_integration.py     # Gemini AI API connection and agentic prompting
    ├── storage.py             # CSV/Pandas data logging and retrieval
    ├── text_processing.py     # RegEx entity extraction and intent routing
    ├── voice_input.py         # SpeechRecognition and MP3/WAV file processing
    └── voice_output.py        # Google Text-to-Speech (gTTS) generation
```

---

## 🛠️ Technology Stack
- **Language**: Python 3.11
- **User Interface**: Streamlit
- **AI / LLM**: Google Gemini (`google-genai`)
- **Audio Processing**: `SpeechRecognition`, `imageio-ffmpeg` (for MP3-to-WAV conversion without system-level ffmpeg installation)
- **Text-to-Speech**: `gTTS`
- **Data Handling**: `pandas`, `csv`, `re` (RegEx)

---

## 🚀 Setup & Installation

### 1. Prerequisites
Ensure you have Python installed. The system relies on standard Python packages, and Windows users do not need to manually install `ffmpeg` binaries, as `imageio-ffmpeg` handles this internally!

### 2. Install Dependencies
Clone the repository, navigate into the directory, and install the required packages:
```bash
pip install -r requirements.txt
```
*(Note: If PyAudio fails to install on Windows, install pipwin first: `pip install pipwin`, then `pipwin install pyaudio`)*

### 3. Run the Application
Launch the Streamlit server:
```bash
streamlit run app.py
```

### 4. Configuration
- Open the web URL provided by Streamlit (usually `http://localhost:8501`).
- In the sidebar, enter your **Google Gemini API Key** (obtainable from Google AI Studio).
- Choose your input method (Text, Microphone, or Audio File Upload) and start chatting!

---

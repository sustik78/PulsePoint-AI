# 🎬 PulsePoint AI
**Turn Long Videos into Viral Shorts Instantly.**

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-FF4B4B)
![OpenAI](https://img.shields.io/badge/AI-OpenAI%20Whisper-412991)
![License](https://img.shields.io/badge/License-MIT-green)

PulsePoint AI is an intelligent video processing pipeline that automatically transforms long-form educational, podcast, or interview content into engaging, vertical short-form videos suitable for TikTok, Instagram Reels, and YouTube Shorts.

---

## ✨ Features

*   **🚀 One-Click Upload**: Simply drag and drop your MP4 files (up to 100MB).
*   **🧠 AI Transcription**: Utilizes **OpenAI Whisper** for state-of-the-art speech-to-text.
*   **✂️ Smart Clipping**: Automatically identifies and extracts 30-second segments from key moments.
*   **📱 Vertical Adaptation**: Smart-crops 16:9 landscape video into 9:16 vertical format.
*   **⚡ Async Processing**: Non-blocking background jobs handling video processing.
*   **📊 Real-time Status**: Live progress tracking of your video jobs.

---

## 🛠️ Tech Stack

*   **Backend**: FastAPI, Uvicorn
*   **Frontend**: Streamlit
*   **Core AI**: OpenAI Whisper (Transcription)
*   **Video Processing**: MoviePy (Editing), Librosa (Audio Analysis), MediaPipe (Face Detection - Coming Soon)

---

## 🚀 Getting Started

### Prerequisites

*   Python 3.8 or higher
*   OpenAI API Key
*   Google Gemini API Key (for future advanced analysis)

### Installation

1.  **Clone the repository**
    ```bash
    git clone https://github.com/yourusername/pulsepoint-ai.git
    cd pulsepoint-ai
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r backend/requirements.txt
    ```

3.  **Configure Environment**
    Ensure your `.env` file is set up in `pulsepoint-ai/`:
    ```env
    OPENAI_API_KEY=sk-your-key-here
    GOOGLE_API_KEY=AIza-your-key-here
    ```

### Running the Application

You need to run the backend and frontend in separate terminals.

**Terminal 1: Backend API**
```bash
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2: Frontend UI**
```bash
cd frontend
streamlit run app.py
```

Visit **http://localhost:8501** in your browser to start using PulsePoint AI!

---

## 🔮 Roadmap

*   [ ] **Emotional Peak Detection**: Use Gemini 1.5 Flash to find the most "exciting" parts of the transcript.
*   [ ] **Smart Face Tracking**: Implement MediaPipe to actively track the speaker's face for dynamic cropping.
*   [ ] **Burn-in Captions**: Add TikTok-style animated captions directly onto the video.
*   [ ] **Hook Generation**: AI-generated flashy headlines for the start of every clip.

---

## 📂 Project Structure

```
pulsepoint-ai/
├── backend/
│   ├── main.py          # FastAPI application entry point
│   ├── transcription.py # OpenAI Whisper integration
│   ├── clipper.py       # MoviePy processing logic
│   └── utils.py         # Helper functions
├── frontend/
│   └── app.py           # Streamlit User Interface
├── uploads/             # Temporary storage for raw videos
└── outputs/             # Processed clips ready for download



```

https://github.com/user-attachments/assets/a0ca8829-584e-4b3e-b0fa-9b0e25db61e7




---

Made with ❤️ by using AntiGravity AI


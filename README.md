# Voice Calculator — Flutter + Python (Flask)

A smart voice-enabled calculator app built **completely by Kowsika G**.  
It allows users to perform **arithmetic calculations** using both **voice commands** and **text input**.  
The app uses a **Flask backend** for computation and **Flutter frontend** for UI and voice interaction.



##  Features

-  Voice Input — Speak calculations like “12 plus 5”
-  Backend Flask Logic — Parses and computes math operations
- TTS Output — Speaks the answer aloud
-  Text Input Mode — Supports manual typing
-  Offline Ready — No need for internet to run
-  Built by **Kowsika G**



## Tech Stack

- **Frontend:** Flutter (speech_to_text, flutter_tts, http)

- **Backend:** Python (Flask, SymPy, Numerizer)
- **Language:** Dart + Python
- **Platform:** Android (Release APK Ready)



## Screenshots

| Home Screen | Listening | Result |
|--------------|------------|--------|
| ![Home](frontend/screenshots/home_screen.png) | ![Listening](frontend/screenshots/listening.png) | ![Result](frontend/screenshots/result.png) |



## Setup Guide

### 🔹 Backend (Flask)

cd backend
python -m venv venv
venv\Scripts\activate     # (On Windows)
pip install -r requirements.txt
python app.py

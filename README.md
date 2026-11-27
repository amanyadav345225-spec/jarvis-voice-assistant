
# Jarvis - Voice Assistant

A simple Python-based voice assistant that listens for the wake word **"Jarvis"** and performs basic tasks using voice commands.

## Features

- Voice recognition using SpeechRecognition.
- Text-to-speech responses using pyttsx3.
- Opens websites like Google, Instagram, Facebook, and YouTube.
- Plays songs using predefined links from a music library.
- Activates when the user says "Jarvis".

## Technologies Used

- Python
- SpeechRecognition
- Pyttsx3
- Webbrowser

## Project Structure

```text
JARVIS/
│
├── main.py
├── musicLibrary.py
├── testing.py
├── levelup/
├── requirements.txt
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
```

2. Navigate to the project directory:

```bash
cd JARVIS
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment (Windows):

```bash
.venv\Scripts\activate
```

5. Install the required packages:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python main.py
```

Allow microphone access when prompted.

## Available Voice Commands

| Voice Command | Action |
|---|---|
| Jarvis | Activates the assistant |
| Open Google | Opens Google |
| Open Instagram | Opens Instagram |
| Open Facebook | Opens Facebook |
| Open YouTube | Opens YouTube |
| Play [song name] | Opens the corresponding song link |

## Requirements

- Python installed on your system.
- Working microphone.
- Internet connection for Google Speech Recognition.
- Required Python packages installed.

## Future Improvements

- Add more voice commands.
- Improve speech recognition.
- Add weather and news functionality.
- Integrate AI-based responses.

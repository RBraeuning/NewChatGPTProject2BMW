# Personal Assistant — Local AI Chatbot Interface

**Personal Assistant** is a lightweight, local web interface that lets you interact with open-source AI models like `gemma3:1b` via [Ollama](https://ollama.com). It’s designed to be fast, private, and customizable — perfect for experimenting with conversational AI directly on your machine.

## What It Does

- Chat with AI models locally using Ollama
- Clean, responsive interface with dark mode and forest-themed background
- Language-aware responses: supports both English and German
- Remembers chat history during session
- Uses a polite, human-like tone and avoids repetition

## How to Use

### 1. Clone or Download the Repository

```bash
git clone https://github.com/YourUsername/PersonalAssistantChatbot.git
```

### 2. Install Python Dependencies

Make sure you have Python installed, then run:

```bash
pip install flask markdown requests langdetect
```

### 3. Start Ollama with the Model

Download and run the model (e.g. `gemma3:1b`) via Ollama:

```bash
ollama pull gemma3:1b
ollama serve
```

> Important: Use `ollama serve` instead of `ollama run` to make the model available to your Flask app.

### 4. Run the Flask App

```bash
python app.py
```

### 5. Open in Browser

Visit [http://localhost:5000](http://localhost:5000) to start chatting.

## Tech Stack

- Python (Flask, Requests, Markdown)
- HTML/CSS (responsive layout, dark theme)
- JavaScript (input handling)
- Ollama for local model inference
- Langdetect for automatic language detection

## Language Support

- Automatically detects whether your input is in German or English
- Responds in the same language
- Uses a polite, natural tone and avoids robotic repetition

## How It Was Created

This chatbot interface was developed during my internship at BMW in Munich, specifically in the department MZ-D-14. The goal was to explore how open-source AI models can be integrated into lightweight, local tools for conversational interaction.

The project was created with the help of AI tools like ChatGPT and Copilot (Personal Assistant), under the guidance of my advisor. It represents a combination of independent development and AI-assisted design.

## Author

Curated & developed by Robert Bräuning (MZ-D-14)

## Responsible Use

This chatbot runs entirely locally and does not send data to external servers. Always verify responses from AI models and use them responsibly.

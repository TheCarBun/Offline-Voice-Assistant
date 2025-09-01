# 🗣️ Offline Voice Assistant 🤖

Welcome to your personal **Offline Voice Assistant**! This project leverages local AI models and voice recognition to provide a privacy-focused, always-available assistant—no internet required for core features.

---

## ✨ Features

- **Wake Word Activation**: Just say the wake word (`butler`) to start interacting.
- **Voice Recognition**: Listens for your commands and questions.
- **Local AI Chat**: Uses [Ollama](https://ollama.ai/) to run AI models like `mistral` on your machine.
- **Web Search Integration**: Optionally performs web searches for queries needing up-to-date information.
- **Transcript Logging**: Keeps a Markdown transcript of your conversations.
- **Custom Persona**: Easily modify the assistant's personality via prompts.

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/TheCarBun/Offline-Voice-Assistant.git
cd Offline-Voice-Assistant
```

### 2. Install Requirements

Make sure you have Python 3.8+ installed.

```bash
pip install -r requirements.txt
```

### 3. Install & Run Ollama

- Download and install Ollama from [here](https://ollama.ai/download).
- Pull the `mistral` model (or your preferred model):

```bash
ollama pull mistral
```

- Start the Ollama server:

```bash
ollama serve
```

### 4. Run the Assistant

```bash
python main.py
```

---

## 🛠️ Usage

1. The assistant listens for the wake word (`butler`).
2. After activation, speak your command or question.
3. The assistant responds using local AI, and optionally performs web searches if needed.
4. All interactions are logged in `transcript.md`.

---

## 📝 File Structure

- `main.py` — Main logic for voice listening, AI interaction, and transcript management.
- `voice.py` — Handles speech-to-text and text-to-speech.
- `transcript.py` — Manages conversation transcripts.
- `web_search.py` — Integrates optional web search.
- `prompts.py` — Stores persona and system prompts.

---

## ⚙️ Configuration

- **Wake Word**: Change the `WAKE_WORD` variable in `main.py`.
- **AI Model**: Set `MODEL_NAME` to your preferred Ollama model.
- **Persona**: Edit `persona_prompt` in `prompts.py` to customize assistant behavior.

---

## 🛡️ Privacy

All processing is done locally. No voice data or chat history is sent to external servers unless you enable web search.

---

## 📄 License

MIT License. See [LICENSE](LICENSE) for details.

---

## 🙏 Credits

- [Ollama](https://ollama.ai/) for local AI models.
- [SpeechRecognition](https://pypi.org/project/SpeechRecognition/) and [pyttsx3](https://pypi.org/project/pyttsx3/) for voice features.

---

## 💡 Ideas & Contributions

Pull requests and suggestions are welcome! Open an issue to discuss your ideas.

---

Enjoy your private, offline AI assistant! 🎙️✨

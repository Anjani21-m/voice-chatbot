\# Voice Chatbot



A Python chatbot that remembers the conversation, replies with text-to-speech, and uses the Groq API.



\## Setup

1\. `pip install -r requirements.txt`

2\. Copy `.env.example` to `.env` and add your Groq API key.

3\. Run `python voice\_bot.py`



\## Status

\- Working: typed input, chat memory, spoken replies

\- Next: cleaning emoji and markdown from replies, microphone input

## Tech Stack
- **Python 3**
- **Groq API** (via the OpenAI-compatible client, model `openai/gpt-oss-20b`)
- **openai** Python library for API calls
- **python-dotenv** for loading the API key from `.env`
- **pyttsx3** for offline text-to-speech

\## Files

\- `voice\_bot.py`: main loop

\- `chatbot\_memory.py`: chatbot with conversation history

\- `speech.py`: text-to-speech


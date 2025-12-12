# 💬 Interactive Chatbot using the Gemini API

This is a simple command-line interface (CLI) chatbot application built in Python that uses the Google Gemini API to have interactive conversations. It leverages the `google-genai` library and maintains conversation history using the `client.chats.create` method.

## ✨ Features

* **Interactive Chat:** Continuous conversation loop from the command line.
* **Conversation History:** Maintains context using the `Chat` service.
* **Environment Variables:** Securely loads the API key from a `.env` file.
* **Graceful Exit:** Supports `quit`, `exit`, and `q` commands to end the session.
* **Error Handling:** Includes basic handling for API and unexpected errors.

## 🛠️ Prerequisites 

* Python 3.8+
* A Gemini API Key (available from Google AI Studio)

## 🚀 Setup and Run

### 1. Installation

Clone the repository and install the required dependencies:

```bash
git clone [gemini_ai_chatbot](https://github.com/WinsWebsA/gemini_ai_chatbot.git)
cd gemini_ai_chatbot
pip install -r requirements.txt
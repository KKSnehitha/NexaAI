# ✨ NexaAI – Offline AI Chatbot

**Your ideas. Your intelligence. Powered locally.**

NexaAI is a lightweight AI chatbot that runs locally on your computer using an open-source Large Language Model (LLM). It provides an interactive chat experience without relying on cloud APIs.

## 🚀 Features

- 🤖 AI-powered conversations
- 🔒 Privacy-focused local processing
- 🌐 Works offline after downloading the model
- ⚡ Streaming responses
- 💬 Conversation history
- 🎨 Interactive dark-themed interface

## 🛠️ Tech Stack

- **Language:** Python
- **Frontend:** Streamlit
- **LLM:** Qwen2.5 Coder 1.5B Instruct
- **Local Inference:** LM Studio

## ⚙️ Setup and Installation

**1. Clone the repository**
```bash
git clone https://github.com/KKSnehitha/NexaAI.git
cd NexaAI
```

**2. Create a virtual environment**
```bash
python -m venv venv
```

**3. Activate it (Windows)**
```bash
venv\Scripts\activate
```

**4. Install dependencies**
```bash
pip install -r requirements.txt
```

**5. Start LM Studio**
- Download and load the Qwen2.5 Coder 1.5B Instruct model.
- Start the local server on port `1234`.

**6. Run NexaAI**
```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## 🔐 Privacy

NexaAI uses local LLM inference through LM Studio. Your prompts are processed locally rather than sent to a cloud AI API. Internet access is needed initially to download the model and dependencies.

## 👩‍💻 Author

**Krishna Snehitha Kodumuri**

- [GitHub](https://github.com/KKSnehitha)
- [LinkedIn](https://linkedin.com/in/krishna-snehitha-kodumuri/)

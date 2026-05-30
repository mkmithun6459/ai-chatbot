# AI Chatbot with Ollama + Streamlit

## Features

* Local AI chatbot using Ollama
* Llama3 integration
* Streamlit web interface
* SQLite database
* Persistent memory
* Multiple conversations
* PDF upload support
* Basic RAG functionality

## Tech Stack

* Python
* Streamlit
* Ollama
* SQLite
* SQLAlchemy
* PyPDF

## Setup

### Clone Repository

```bash
git clone https://github.com/mkmithun6459/ai-chatbot.git
cd ai-chatbot
```

### Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Install Ollama

Install Ollama from:
https://ollama.com

Pull model:

```bash
ollama pull llama3
```

### Initialize Database

```bash
python3 init_db.py
```

### Run Application

```bash
streamlit run app.py
```

## Future Improvements

* Advanced RAG
* Vector database
* Authentication
* OCR support
* Cloud deployment

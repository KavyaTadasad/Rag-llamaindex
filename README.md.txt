# LlamaIndex RAG Chatbot

This project is a simple Retrieval-Augmented Generation (RAG) chatbot built using LlamaIndex and Ollama.
It allows you to ask questions based on your own documents using a local AI setup.

---

## Features

* Document-based question answering
* Uses local LLM (llama3 via Ollama)
* Works offline (no API key required)
* Simple command-line interface

---

## Tech Stack

* Python
* LlamaIndex
* Ollama

---

## Project Structure

```
rag-llamaindex/
│
├── app.py
├── data/
│   └── sample.txt
├── storage/
├── requirements.txt
└── README.md
```

---

## Setup

1. Clone the repository

```bash
git clone https://github.com/your-username/rag-llamaindex.git
cd rag-llamaindex
```

2. Create virtual environment

```bash
python -m venv .venv
.\.venv\Scripts\activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Run Ollama

```bash
ollama pull llama3
ollama serve
```

5. Add your documents in the `data/` folder

6. Run the application

```bash
python app.py
```

---

## Usage

After running:

```
Ask a question:
```

Example:

```
What is AI?
```

---

## Notes

* First run may take time to create index
* Make sure Ollama is running
* Add content in `data/` for better results

---

## Author

AI Developer
Currently learning Generative AI and building RAG applications
Java Backend

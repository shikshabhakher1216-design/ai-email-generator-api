# ai-email-generator-api
"A modular RESTful API built with FastAPI, LangChain, and Groq (Llama 3.1) that generates professional, customized emails based on recipient, subject, purpose, and tone."

# 📧 AI Email Generator API (FastAPI + LangChain + Groq)

A modular and lightweight RESTful API built using **FastAPI**, **LangChain Core**, and **Groq Cloud API** (`llama-3.1-8b-instant`). It automatically formats and generates tailored, professional emails based on prompt parameters such as recipient, subject, purpose, and desired tone.

---

## 📌 Features

* **⚡ Fast & Scalable:** Built on **FastAPI** with asynchronous endpoint handling.
* **🤖 Powered by Llama 3.1:** High-speed inference using Groq's `llama-3.1-8b-instant` LLM engine.
* **🎯 Structured Prompts:** Leverages **LangChain's `PromptTemplate`** to guarantee structured, clean email outputs without unnecessary conversational filler.
* **✅ Payload Validation:** Strictly validated request models using **Pydantic**.

---

## 🧰 Tech Stack

* **Framework:** FastAPI
* **LLM Orchestration:** LangChain (`langchain-core`, `langchain-groq`)
* **Inference Provider:** Groq API (`llama-3.1-8b-instant`)
* **Validation & Server:** Pydantic, Uvicorn

---

## 📁 File Structure

* **`main.py`**: Handles API route instantiation and Uvicorn server execution.
* **`schemas.py`**: Contains Pydantic models (`EmailRequest`) for request body validation.
* **`llm.py`**: Configures the LangChain prompt template, environment checks, and Groq LLM chain invocation.
* **`requirements.txt`**: Package dependencies.

---

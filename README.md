📈 Dynamic Financial Data Analyst (LangChain + Gemini)

A powerful Streamlit application that uses LangChain and Google Gemini to transform CSV financial data into actionable insights. Users can upload a file, ask questions in natural language, and receive AI-generated summaries and data visualizations.

## 🚀 Features

Upload any financial CSV and instantly see a data preview.

Toggle between a compact view (head) and the full dataset with a simple checkbox.

Ask complex questions in plain English (e.g., "What were my top 5 expenses in September?").

Receive AI-generated summaries with the exact calculated figures.

Automatically generates Python code for data visualizations using Matplotlib and Seaborn.

Efficiently processes data by sending only the data's structure to the LLM, ensuring privacy and speed.

Powered by Gemini 1.5 Pro through LangChain’s ChatGoogleGenerativeAI.

Simple, clean Streamlit interface.

## 🛠️ Tech Stack

Python 3.10+

Streamlit – Frontend for quick prototyping.

LangChain – Prompt templates, output parsers, and LLM integration.

Google Gemini API – LLM backend for reasoning and code generation.

Pandas – For robust data manipulation.

Matplotlib & Seaborn – For creating data visualizations.

python-dotenv – To manage API keys securely.


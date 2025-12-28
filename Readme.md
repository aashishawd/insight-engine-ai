📈 InsightEngine AI


A professional, GPT-style document intelligence platform for high-speed research and analysis. InsightEngine AI transforms stagnant PDF documents into interactive intelligence. Built with a "chat-first" philosophy, it allows users to upload complex business reports, resumes, or research papers and query them using Google's state-of-the-art Gemini 1.5 Flash model.


✨ Key Features

GPT-Inspired UI: A centered, clean chat interface designed for focus and readability.

Document Intelligence: Seamlessly extracts text from PDF uploads for immediate context-aware chatting.

Smart Analysis: Capable of summarizing, extracting action items, or performing sentiment analysis on demand.

Privacy-Centric: No hardcoded API keys. The session activates only when you provide your key in the secure sidebar.

2025 Tech Stack: Leverages Streamlit for the frontend and Google Gemini for the reasoning engine.


🛠️ Installation & Setup

1. Initialize Virtual Environment (venv)
Using a virtual environment ensures that your project's dependencies are isolated and won't break your global Python installation.

On Windows:
Bash
# Create the environment
python -m venv venv

# Activate it
venv\Scripts\activate

On Mac / Linux:
Bash
# Create the environment
python3 -m venv venv

# Activate it
source venv/bin/activate


2. Install Requirements With your virtual environment active, install the necessary libraries:
Bash
pip install -r requirements.txt


3. Get Your API Key
Visit Google AI Studio.

Click "Get API key" and create a new key.

Keep this key handy; you will paste it into the app's sidebar.


🚀 How to Run & Demo
Launch the application from your terminal:

Bash
streamlit run app.py
In the Sidebar: * Upload a PDF file (e.g., a sample resume or business report).

Paste your Gemini API Key.

CRITICAL: Press Enter on your keyboard after pasting the key to initialize the session.

In the Chat: Ask questions like:

"Summarize the top 3 risks mentioned in this document."

"Rewrite the 'Experience' section of this resume to sound more results-oriented."
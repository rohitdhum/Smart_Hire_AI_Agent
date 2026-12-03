# SmartHire AI Mock Interview Agent

**An AI-powered technical mock interview application built with Python, Streamlit, and a locally running Llama 3 model through Ollama.**

Developed by **Rohit Navin Dhumal**

---

# Project Overview

Marvellous SmartHire AI Agent helps students and job candidates practise technical interviews. A candidate selects an interview mode, answers technical questions, and receives AI-generated feedback. The application extracts a score from the model's response, keeps the interview results during the session, calculates the overall score, and generates a downloadable text report.

This repository supports a **local Streamlit interface**. Streamlit runs on your computer and communicates with Ollama running on the same computer. It does not require Streamlit Community Cloud, Groq, or a cloud API key.

# Features

- **Two interview modes:** Full Interview and Topic-wise Interview.
- **Technical question bank:** Python, OOP, Machine Learning, Deep Learning, Transformer, LLM, RAG, and AI Agent.
- **LLM-based evaluation:** Sends the candidate's answer to Llama 3 with a structured evaluation prompt.
- **Feedback:** Displays the evaluation, missing points, an improved answer, and an interview suggestion, according to the prompt and model response.
- **Score extraction:** Extracts a score out of 10 from the LLM response.
- **Interview history:** Keeps submitted answers and evaluations in the current application session.
- **Performance summary:** Calculates the total and average scores and classifies overall performance.
- **Report generation:** Saves a text report in the local `reports/` folder and provides a browser download button.
- **Local execution:** Uses Ollama rather than a hosted LLM API.

# Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language and application logic |
| Streamlit | Browser-based local user interface |
| Ollama | Runs the Llama model locally |
| Llama 3 (`llama3`) | Generates interview feedback |
| Requests | Sends HTTP requests to the Ollama API |
| Object-Oriented Programming | Organizes interview logic in `MockInterviewAgent` |
| JSON | Format used by the Ollama API request and response |
| `os` and `datetime` | Creates the report folder and timestamped report filenames |

# Project Structure

Keep the following files in the same project root folder:

```text
SmartHire_AI_Agent/
│
├── Smart_Hire_AI_Agent.py       # Original command-line application (optional)
├── streamlit_app.py             # Local Streamlit application entry point
├── questions.py                 # Technical interview question bank
├── interview_agent.py           # Prompt creation, evaluation, scoring, and history
├── LLM_Engine.py                # Communication with local Ollama API
├── report_generator.py          # Saves interview reports as text files
├── requirements.txt             # Python dependencies
├── README.md                    # Project documentation
└── reports/                     # Generated reports (created when needed)
```

**Important:** Python import names must match the actual filenames. For example, if `interview_agent.py` contains `from LLM_Engine import ask_llm`, the file must be named `LLM_Engine.py` with matching capitalization. Keep all imported project modules in the project root unless you also update the imports.

# How the Application Works

1. Run `Streamlit_app.py` using Streamlit.
2. Enter the candidate's name in the sidebar.
3. Choose **Full Interview** or **Topic-wise Interview**. For a topic-wise interview, select a topic.
4. The application retrieves the relevant questions from `Questions.py`.
5. The candidate enters an answer in the Streamlit text area and submits it.
6. `MockInterviewAgent.evaluate_answer()` builds a structured prompt containing the candidate name, topic, question, and answer.
7. `ask_llm()` in `LLM_Engine.py` sends the prompt to the local Ollama API at `http://localhost:11434/api/generate`.
8. Ollama runs the `llama3` model and returns a generated response.
9. `extract_score()` attempts to extract a score between 0 and 10. The evaluation and score are added to the agent's in-memory interview history.
10. After the interview ends, `generate_final_report()` calculates the total and average score and prepares the report.
11. `save_report()` stores a timestamped `.txt` report in the local `reports/` folder. Streamlit also provides a download button.

## Architecture Flow

```text
Candidate
   |
   v
Streamlit UI (streamlit_app.py)
   |
   v
Question Bank (questions.py)
   |
   v
MockInterviewAgent (interview_agent.py)
   |
   v
LLM Engine (LLM_Engine.py)
   |
   v
Ollama Local API --> Llama 3 (llama3)
   |
   v
Evaluation and Score Extraction
   |
   v
Interview History and Final Report
   |
   v
reports/ folder + Browser Download
```

# Requirements

- Windows, macOS, or Linux computer.
- Python **3.11 or newer** is recommended for current Streamlit releases.
- Ollama installed and available from the terminal.
- The `llama3` model downloaded in Ollama.
- Internet access may be needed to install Python packages and download the model initially. Interview inference itself runs locally once the model is installed and Ollama is running.

# Installation and Setup (Windows)

## 1. Open the project folder

Open Command Prompt and change directory to the folder containing the project files. Example:

```cmd
cd "C:\Users\YOUR_USER\Desktop\SmartHire_AI_Agent"
```

Replace the example path with the actual location of your project.

## 2. Check Python

```cmd
python --version
```

If you have Python 3.11 installed through the Python launcher, you can create the environment with:

```cmd
py -3.11 -m venv .venv
```

Otherwise, use the Python executable you intend to use:

```cmd
python -m venv .venv
```

### 3. Activate the virtual environment

```cmd
.venv\Scripts\activate
```

## 4. Install Python dependencies

```cmd
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The current `requirements.txt` contains:

```text
streamlit
requests
```

Ollama is a separate application and is **not** installed through `pip`.

## 5. Install and check Ollama

Install Ollama from its official website: <https://ollama.com/download>.

Check that Ollama is available:

```cmd
ollama --version
```

Check the models installed locally:

```cmd
ollama list
```

If `llama3` is not listed, download it:

```cmd
ollama pull llama3
```

Test the model:

```cmd
ollama run llama3
```

Enter a test prompt and confirm that the model responds. Type `/bye` to exit the interactive model session. Ollama must be running while you use the Streamlit application.

## 6. Run the Streamlit application

From the project root, with the virtual environment activated, run:

```cmd
python -m streamlit run streamlit_app.py
```

Streamlit normally opens the application in your browser at:

<http://localhost:8501>

If the browser does not open automatically, copy that address into your browser.

To stop the application, return to the terminal and press **Ctrl+C**.

# Running the Original Command-Line Version

The original terminal-based application can be kept alongside the Streamlit interface. To run it, use:

```cmd
python Smart_Hire_AI_Agent.py
```

Run either application from the project root so Python can locate the other project modules.

# Reports

When an interview is completed, the application calls `save_report()` from `ReporstGenerator.py`. A report is written as a timestamped text file under the local `reports/` directory. The Streamlit interface also displays a report preview and a download button.

The interview history is held in application memory during the active session. This project does not currently use a database for permanent candidate or interview-history storage.

# Troubleshooting

| Problem | What to check |
|---|---|
| `ModuleNotFoundError: No module named 'questions'` | Confirm `Questions.py` is in the same project root as `Streamlit_app.py`, and run Streamlit from that folder. |
| `ModuleNotFoundError: No module named 'LLM_Engine'` | Make the import statement's spelling and capitalization match the actual filename exactly. |
| `No module named streamlit` | Activate the virtual environment and run `pip install -r requirements.txt`. |
| `No module named requests` | Activate the virtual environment and run `pip install requests`. |
| Ollama connection error | Make sure Ollama is running locally and check that `ollama list` shows the `llama3` model. |
| Model not found | Run `ollama pull llama3`, then retry. |
| Streamlit opens on a different port | Use the local URL printed in the terminal. |
| Report is not saved | Check that the project folder is writable and inspect the error displayed by the application. |

# Limitations

- The question bank is currently a predefined list in `Questions.py`.
- LLM-generated evaluations and scores can vary and should be treated as practice feedback, not as an authoritative hiring decision.
- Score extraction relies on the model returning a score in the expected text format. Unexpected formatting can result in a score of zero.
- Interview history is kept in memory for the active session; a database is not currently connected.
- The application is designed for local use. The computer, Streamlit process, and Ollama service must remain available while the interview is in use.
- This local version does not deploy the application publicly and does not use Streamlit Community Cloud or a cloud LLM API.

## Future Scope

- Add a database such as MySQL or PostgreSQL for persistent candidate profiles and interview history.
- Add structured JSON output validation for more reliable score extraction.
- Create a topic-wise performance dashboard with charts.
- Add difficulty levels and a larger question bank.
- Explore voice-based interviews using speech-to-text and text-to-speech.
- Add RAG to retrieve relevant technical reference material for answer feedback.
- Add authentication and candidate-specific report history.

# Author

**Rohit Navin Dhumal**  
Project: **SmartHire AI Agent**  

---
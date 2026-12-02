# SmartHire AI Mock Interview Agent

A text-based AI mock interview application built with Python and a locally running Llama 3 model through Ollama. The application asks technical interview questions, evaluates the candidate's answers with an LLM, extracts scores, maintains interview history, calculates overall performance, and saves a final interview report as a text file.

# Features

- **Full interview mode** – asks all questions from the question bank.
- **Topic-wise interview mode** – lets the candidate select a topic.
- **LLM-based answer evaluation** – sends the question and candidate's answer to Llama 3 through the Ollama API.
- **Structured feedback** – requests a score, evaluation, missing points, an improved answer, and an interview suggestion.
- **Score extraction** – extracts the numerical score from the LLM response.
- **Interview history** – stores each question, answer, evaluation, and score during the session.
- **Final performance report** – calculates the total and average score and provides question-wise analysis.
- **Automatic report saving** – saves the report as a timestamped `.txt` file in the `reports` directory.

# Technologies Used

- Python
- Ollama
- Llama 3
- Requests library

# Project Structure

Make sure the filenames in your local project match the imports in your Python files. The structure below uses `LLM_Engine.py` because the shared `InterviewAgent.py` code imports `from LLM_Engine import ask_llm`.

```text
Smart_Hire_AI_Agent/
│
├── Smart_Hire_AI_Agent.py   # Main application and menu
├── questions.py             # Technical interview question bank
├── interview_agent.py       # Interview logic, prompt creation, scoring and history
├── LLM_Engine.py            # Communication with the Ollama API
├── report_generator.py      # Saves interview reports
├── requirements.txt         # Python dependencies
├── README.md                # Project documentation
└── reports/                 # Generated reports (created when needed)
```

> **Important:** Windows usually treats filenames as case-insensitive, but GitHub-hosted Linux environments are case-sensitive. If your actual file is named `llm_engine.py` in lowercase, change the import in `InterviewAgent.py` to `from LLM_Engine import ask_llm`, or rename the file and keep the import consistent. Do not keep two differently cased copies.

# Prerequisites

1. Python 3.9 or later is recommended.
2. Ollama must be installed.
3. The Llama 3 model must be downloaded in Ollama.
4. The Ollama service must be running locally.

Check your Python installation:

```bash
python --version
```

Check whether Ollama is installed and which models are available:

```bash
ollama --version
ollama list
```

Download the model if it is not already installed:

```bash
ollama pull llama3
```

The application is configured to use the model name `llama3` and the local Ollama generate endpoint:

```text
http://localhost:11434/api/generate
```

# Installation

Create and activate a virtual environment (recommended).

**Windows CMD:**

```cmd
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the Python dependencies:

```bash
python -m pip install -r requirements.txt
```

# Run the Application

Start Ollama if it is not already running. In a separate terminal, you can test the model with:

```bash
ollama run llama3
```

Then open a terminal in the project directory and run:

```bash
python Smart_Hire_AI_Agent.py
```

Follow the on-screen prompts:

1. Enter the candidate's name.
2. Select **1** for a full interview, **2** for a topic-wise interview, or **3** to exit.
3. Enter an answer when each question is displayed.
4. Review the LLM evaluation and choose whether to continue.
5. After the interview, review the final report saved in the `reports` directory.

# How It Works

1. The main program loads the question bank from `Questions.py`.
2. `MockInterviewAgent` selects each question and builds an evaluation prompt.
3. The `ask_llm()` function in `LLM_Engine.py` sends the prompt to Ollama using an HTTP POST request.
4. Llama 3 returns an evaluation.
5. The agent extracts a score and stores the interview interaction in its history.
6. At the end of the interview, the agent calculates the average score and creates a detailed report.
7. `Report_Generator.py` saves the report in the `reports` directory with a timestamp in its filename.

# Example Report Output

The generated report includes:

- Candidate name
- Number of questions asked
- Total score
- Average score out of 10
- Overall performance feedback
- Question-wise candidate answers, scores, and LLM evaluations

Generated reports are local output files. They are not automatically uploaded to GitHub.

# Troubleshooting

## `ModuleNotFoundError`

Confirm that all Python modules are in the same project directory and that each import matches the exact module filename, including capitalization.

## Ollama connection error

- Confirm Ollama is installed and running.
- Run `ollama list` and confirm that `llama3` is installed.
- Try `ollama run llama3` to test the model.
- Confirm the application can reach `http://localhost:11434`.

## Model not found

Download the configured model:

```bash
ollama pull llama3
```

# Limitations and Notes

- The application requires Ollama and the Llama 3 model to be available locally; it does not call a hosted LLM service.
- Evaluation quality depends on the model response and the prompt. LLM-generated scores are estimates and should not be treated as objective hiring decisions.
- The score extraction logic expects a score in a format such as `Score: 7/10`.
- The current question bank is fixed in `Questions.py`; adding or editing questions requires changing that file.
- This is a text-based application; it does not currently provide a web or graphical interface.

# Future Enhancements

- Add configurable question counts and difficulty levels.
- Improve score parsing and validate LLM output formats.
- Add retry handling and clearer API error messages.
- Export reports to PDF or CSV.
- Add a graphical or web-based interface.
- Support additional local or hosted language models.

# Author

**Rohit Navin Dhumal**

# Acknowledgement

This project was developed as a practical learning project to explore Python, prompt engineering, local LLM integration, AI-agent workflows, answer evaluation, and report generation.
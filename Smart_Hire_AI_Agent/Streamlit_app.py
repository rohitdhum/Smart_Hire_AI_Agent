"""
Local Streamlit interface for Rohit's SmartHire AI Agent.

This app reuses the existing project modules:
- questions.py
- interview_agent.py
- LLM_Engine.py (through interview_agent.py)
- report_generator.py

Run from the project root with:
    python -m streamlit run streamlit_app.py
"""

from pathlib import Path
import re

import streamlit as st

from Questions import questions
from InterviewAgent import MockInterviewAgent
from ReportsGenerator import save_report


# ---------------------------------------------------------------------
# Streamlit page configuration
# ---------------------------------------------------------------------
st.set_page_config(
    page_title="Rohit's SmartHire AI Agent",
    page_icon="🎯",
    layout="wide",
)


# ---------------------------------------------------------------------
# Session state
# ---------------------------------------------------------------------
DEFAULT_STATE = {
    "agent": None,
    "student_name": "",
    "selected_questions": [],
    "current_index": 0,
    "evaluations": [],
    "interview_started": False,
    "interview_completed": False,
    "interview_id": 0,
    "final_report": "",
    "report_download_content": "",
    "report_path": "",
    "last_error": "",
}

for state_key, default_value in DEFAULT_STATE.items():
    if state_key not in st.session_state:
        st.session_state[state_key] = default_value


def reset_interview_state():
    """Reset the current interview while keeping the Streamlit app open."""
    st.session_state.agent = None
    st.session_state.student_name = ""
    st.session_state.selected_questions = []
    st.session_state.current_index = 0
    st.session_state.evaluations = []
    st.session_state.interview_started = False
    st.session_state.interview_completed = False
    st.session_state.final_report = ""
    st.session_state.report_download_content = ""
    st.session_state.report_path = ""
    st.session_state.last_error = ""


def is_llm_connection_error(response_text):
    """Detect the connection-error text returned by the existing LLM engine."""
    return "LLM CONNECTION ERROR" in str(response_text).upper()


def finish_interview():
    """Generate and save the report for the answers collected so far."""
    report_text = st.session_state.agent.generate_final_report()
    st.session_state.final_report = report_text

    try:
        report_filename = save_report(
            st.session_state.student_name,
            report_text,
        )
        st.session_state.report_path = str(report_filename)

        # Use the saved file contents for downloading, including its header/footer.
        report_file = Path(report_filename)
        if report_file.exists():
            st.session_state.report_download_content = report_file.read_text(
                encoding="utf-8"
            )
        else:
            st.session_state.report_download_content = report_text

    except OSError as error:
        st.session_state.report_path = ""
        st.session_state.report_download_content = report_text
        st.session_state.last_error = (
            f"The report was generated but could not be saved to disk: {error}"
        )

    st.session_state.interview_completed = True


# ---------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------
st.title("🎯 Rohit's SmartHire AI Agent")
st.subheader("AI-Powered Technical Mock Interview")
st.write(
    "Practice technical interview questions, receive LLM-based feedback, "
    "review your scores, and save your interview report."
)
st.caption("Local version: Streamlit interface + your existing local Ollama setup")
st.divider()


# ---------------------------------------------------------------------
# Sidebar: candidate and interview setup
# ---------------------------------------------------------------------
with st.sidebar:
    st.header("Interview Setup")

    candidate_name = st.text_input(
        "Candidate name",
        placeholder="Enter your name",
        key="candidate_name_input",
    )

    interview_mode = st.radio(
        "Select interview mode",
        ["Full Interview", "Topic-wise Interview"],
        key="interview_mode_input",
    )

    available_topics = list(dict.fromkeys(
        question_item["topic"] for question_item in questions
    ))

    selected_topic = None
    if interview_mode == "Topic-wise Interview":
        selected_topic = st.selectbox(
            "Select topic",
            available_topics,
            key="selected_topic_input",
        )

    start_clicked = st.button(
        "Start / Restart Interview",
        type="primary",
        use_container_width=True,
    )

    if start_clicked:
        if not candidate_name.strip():
            st.error("Please enter the candidate name before starting.")
        else:
            if interview_mode == "Full Interview":
                questions_for_interview = list(questions)
            else:
                questions_for_interview = [
                    question_item
                    for question_item in questions
                    if question_item["topic"] == selected_topic
                ]

            if not questions_for_interview:
                st.error("No questions were found for the selected interview mode.")
            else:
                st.session_state.interview_id += 1
                st.session_state.agent = MockInterviewAgent(candidate_name.strip())
                st.session_state.student_name = candidate_name.strip()
                st.session_state.selected_questions = questions_for_interview
                st.session_state.current_index = 0
                st.session_state.evaluations = []
                st.session_state.interview_started = True
                st.session_state.interview_completed = False
                st.session_state.final_report = ""
                st.session_state.report_download_content = ""
                st.session_state.report_path = ""
                st.session_state.last_error = ""
                st.rerun()

    st.divider()
    st.caption("Local Ollama must be running before you submit an answer.")
    st.code("ollama list", language="powershell")
    st.caption("Start the local model if needed:")
    st.code("ollama run llama3", language="powershell")


# ---------------------------------------------------------------------
# Main interview view
# ---------------------------------------------------------------------
if not st.session_state.interview_started:
    st.info(
        "Enter the candidate name and select an interview mode in the sidebar, "
        "then click **Start / Restart Interview**."
    )

elif st.session_state.interview_started and not st.session_state.interview_completed:
    total_questions = len(st.session_state.selected_questions)
    question_index = st.session_state.current_index

    st.subheader(f"Welcome, {st.session_state.student_name}")
    st.write(
        f"Interview progress: **{question_index} of {total_questions} questions completed**"
    )
    st.progress(question_index / total_questions if total_questions else 0.0)

    # Show evaluations from questions already answered.
    if st.session_state.evaluations:
        with st.expander("View previous question evaluations", expanded=False):
            for result_number, result in enumerate(
                st.session_state.evaluations, start=1
            ):
                st.markdown(
                    f"**Question {result_number} — {result['topic']} — "
                    f"Score: {result['score']}/10**"
                )
                st.write(result["question"])
                st.markdown(result["evaluation"])
                st.divider()

    if question_index < total_questions:
        current_question = st.session_state.selected_questions[question_index]

        st.markdown(f"### Question {question_index + 1}")
        st.write(f"**Topic:** {current_question['topic']}")
        st.markdown(f"**{current_question['question']}**")

        form_key = f"answer_form_{st.session_state.interview_id}_{question_index}"
        answer_key = f"answer_text_{st.session_state.interview_id}_{question_index}"

        with st.form(key=form_key):
            candidate_answer = st.text_area(
                "Enter your answer",
                height=180,
                placeholder="Type your technical answer here...",
                key=answer_key,
            )
            evaluate_clicked = st.form_submit_button(
                "Evaluate Answer",
                type="primary",
                use_container_width=True,
            )

        if evaluate_clicked:
            if not candidate_answer.strip():
                st.warning("Please enter an answer before submitting.")
            else:
                try:
                    with st.spinner("Connecting to the local Llama model and evaluating your answer..."):
                        evaluation = st.session_state.agent.evaluate_answer(
                            current_question["topic"],
                            current_question["question"],
                            candidate_answer.strip(),
                        )

                    # The existing LLM_Engine returns an error message instead
                    # of raising an exception if Ollama cannot be reached.
                    if is_llm_connection_error(evaluation):
                        # Undo the failed entry because it is not a real evaluation.
                        if st.session_state.agent.history:
                            last_entry = st.session_state.agent.history[-1]
                            if (
                                last_entry.get("question") == current_question["question"]
                                and last_entry.get("answer") == candidate_answer.strip()
                            ):
                                st.session_state.agent.total_score -= last_entry.get("score", 0)
                                st.session_state.agent.history.pop()

                        st.error(
                            "The LLM could not be reached. Your answer was not recorded. "
                            "Make sure Ollama is running and the llama3 model is available."
                        )
                        st.code(str(evaluation))
                    else:
                        recorded_result = st.session_state.agent.history[-1]
                        st.session_state.evaluations.append({
                            "topic": current_question["topic"],
                            "question": current_question["question"],
                            "answer": candidate_answer.strip(),
                            "evaluation": evaluation,
                            "score": recorded_result["score"],
                        })

                        st.session_state.current_index += 1

                        if st.session_state.current_index >= total_questions:
                            finish_interview()

                        st.rerun()

                except Exception as error:
                    st.error(f"An error occurred while evaluating the answer: {error}")

        if st.button(
            "Finish Interview Now",
            key=f"finish_early_{st.session_state.interview_id}_{question_index}",
        ):
            finish_interview()
            st.rerun()


# ---------------------------------------------------------------------
# Final report view
# ---------------------------------------------------------------------
if st.session_state.interview_completed:
    st.success("Interview completed. Your report is ready.")
    st.header("Final Interview Report")

    agent = st.session_state.agent
    total_answered = len(agent.history) if agent else 0
    total_score = agent.total_score if agent else 0
    average_score = total_score / total_answered if total_answered else 0.0

    metric_col1, metric_col2, metric_col3 = st.columns(3)
    metric_col1.metric("Questions answered", total_answered)
    metric_col2.metric("Total score", total_score)
    metric_col3.metric("Average score", f"{average_score:.2f}/10")

    st.text_area(
        "Report preview",
        value=st.session_state.final_report,
        height=360,
    )

    download_data = (
        st.session_state.report_download_content
        or st.session_state.final_report
    )
    safe_name = re.sub(
        r"[^A-Za-z0-9_-]+",
        "_",
        st.session_state.student_name,
    ).strip("_") or "Student"

    st.download_button(
        label="Download Interview Report",
        data=download_data,
        file_name=f"Rohit's_SmartHire_{safe_name}_Report.txt",
        mime="text/plain",
        use_container_width=True,
    )

    if st.session_state.report_path:
        st.caption(f"A copy was also saved locally at: {st.session_state.report_path}")

    if st.session_state.last_error:
        st.warning(st.session_state.last_error)

    if st.button("Start a New Interview", type="primary"):
        reset_interview_state()
        st.rerun()


# ---------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------
st.divider()
st.caption(
    "| Rohit's SmartHire AI Agent |" 
    "| Developed by Rohit Navin Dhumal |"
)

import streamlit as st

from ai_interviewer import (
    generate_questions,
    evaluate_answer_ai,
    generate_interview_summary
)

from database import create_database, save_interview, get_interviews


# PAGE SETUP

if "page" not in st.session_state:
    st.session_state.page = "home"

if "nav_choice" not in st.session_state:
    st.session_state.nav_choice = "Home"


# PAGE DESIGN

st.set_page_config(
    page_title="AI Mock Interviewer",
    page_icon="🎯",
    layout="wide"
)


# CREATE DATABASE

create_database()


# SIDEBAR

st.sidebar.title("✦ AI Mock Interviewer")
st.sidebar.caption("Your personal interview practice space")
st.sidebar.divider()

st.sidebar.write("NAVIGATION")

page_option = st.sidebar.radio(
    "Go to",
    ["Home", "Interview History", "About"],
    key="nav_choice",
    disabled=(st.session_state.page == "interview")
)

if st.session_state.page != "interview":

    if page_option == "Home":
        st.session_state.page = "home"

    elif page_option == "Interview History":
        st.session_state.page = "history"

    elif page_option == "About":
        st.session_state.page = "about"


# HOME PAGE

if st.session_state.page == "home":

    st.caption("✦ AI POWERED INTERVIEW PREPARATION")

    st.title("Prepare. Practice. Improve.")

    st.write(
        "Build your confidence and improve your interview skills "
        "with personalised AI-powered practice sessions."
    )

    st.divider()

    # FEATURES

    st.subheader("What you get")

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.subheader("🎯 Practice Questions")
            st.write(
                "Choose from multiple subjects "
                "and difficulty levels."
            )

    with col2:
        with st.container(border=True):
            st.subheader("🤖 AI Evaluation")
            st.write(
                "Get scores and feedback "
                "on every answer."
            )

    with col3:
        with st.container(border=True):
            st.subheader("📊 Performance Review")
            st.write(
                "Understand your strengths "
                "and areas to improve."
            )

    st.write("")

    # INTERVIEW SETUP

    with st.container(border=True):

        st.title("🚀 Start Your Interview")

        st.write(
            "Enter your details and customise your practice session."
        )

        st.divider()

        name = st.text_input(
            "Your Name",
            placeholder="Enter your name"
        )

        col1, col2 = st.columns(2)

        with col1:

            subject = st.selectbox(
                "Choose Subject",
                ["Python", "C++", "DBMS", "AIML", "HR"]
            )

        with col2:

            level = st.selectbox(
                "Choose Difficulty",
                ["Beginner", "Intermediate", "Advanced"]
            )

        st.caption(
            "📝 You will get 5 random questions in each interview."
        )

        if st.button(
            "Start Interview →",
            use_container_width=True
        ):

            if name.strip() == "":
                st.warning("Please enter your name.")

            else:

                st.session_state.name = name
                st.session_state.subject = subject
                st.session_state.level = level

                st.session_state.questions = generate_questions(
                    subject, level
                )

                st.session_state.current_question = 0
                st.session_state.answers = []
                st.session_state.feedback = []
                st.session_state.scores = []

                st.session_state.saved = False
                st.session_state.interview_summary = None
                st.session_state.answer_submitted = False

                st.session_state.page = "interview"

                st.rerun()


# INTERVIEW PAGE

if (
    st.session_state.page == "interview"
    and st.session_state.current_question
    < len(st.session_state.questions)
):

    st.caption("AI MOCK INTERVIEW")

    st.title("Your Interview")

    st.write("Welcome,", st.session_state.name)

    col1, col2 = st.columns(2)

    with col1:
        st.info(f"Subject: {st.session_state.subject}")

    with col2:
        st.info(f"Difficulty: {st.session_state.level}")

    st.divider()

    current = st.session_state.current_question
    total = len(st.session_state.questions)

    st.subheader(f"Question {current + 1} of {total}")

    st.progress((current + 1) / total)

    st.caption(
        f"{current} out of {total} questions completed"
    )

    question = st.session_state.questions[current]

    with st.container(border=True):
        st.subheader("Your Question")
        st.write(question)

    answer = st.text_area(
        "Write your answer here",
        key=f"answer_{current}",
        height=180,
        disabled=st.session_state.answer_submitted,
        placeholder="Type your answer..."
    )

    # SUBMISSION FUNCTION

    def submit_current_answer(user_answer):

        if st.session_state.answer_submitted:
            return

        st.session_state.answer_submitted = True

        if user_answer.strip() == "":

            result = {
                "score": 0,
                "feedback": "No answer was provided.",
                "missing_points": "No answer provided.",
                "improved_answer": (
                    "Try attempting this question "
                    "in your next interview."
                )
            }

        else:

            try:

                with st.spinner("AI is evaluating your answer..."):

                    result = evaluate_answer_ai(
                        user_answer,
                        question,
                        st.session_state.subject
                    )

            except Exception as e:

                st.error(f"Evaluation error: {e}")

                result = {
                    "score": 0,
                    "feedback": "Evaluation could not be completed.",
                    "missing_points": "Try again later.",
                    "improved_answer": user_answer
                }

        st.session_state.answers.append(user_answer)

        st.session_state.feedback.append(result)

        st.session_state.scores.append(
            result.get("score", 0)
        )

        st.session_state.current_question += 1

        st.session_state.answer_submitted = False

        st.rerun()

    # SUBMIT BUTTON

    if st.button(
        "Submit Answer →",
        disabled=st.session_state.answer_submitted,
        use_container_width=True
    ):

        if answer.strip() == "":
            st.warning("Please enter your answer.")

        else:
            submit_current_answer(answer)


# COMPLETION PAGE

if (
    st.session_state.page == "interview"
    and st.session_state.current_question
    >= len(st.session_state.questions)
):

    st.title("🎉 Interview Dashboard")

    st.success("You have completed your interview!")

    total_score = sum(st.session_state.scores)

    max_score = len(st.session_state.questions) * 5

    percentage = (
        total_score / max_score
    ) * 100 if max_score else 0

    # SAVE RESULT

    if not st.session_state.get("saved", False):

        save_interview(
            st.session_state.name,
            st.session_state.subject,
            st.session_state.level,
            total_score,
            percentage
        )

        st.session_state.saved = True

        st.success("Your interview result has been saved!")

    # AI SUMMARY

    if st.session_state.interview_summary is None:

        with st.spinner(
            "AI is analysing your complete interview..."
        ):

            st.session_state.interview_summary = (
                generate_interview_summary(
                    st.session_state.subject,
                    st.session_state.level,
                    st.session_state.questions,
                    st.session_state.answers,
                    st.session_state.scores
                )
            )

    summary = st.session_state.interview_summary

    st.subheader("Your Overall AI Review")

    with st.container(border=True):
        st.write(summary["overall_summary"])

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):
            st.subheader("💪 Your Strengths")
            st.write(summary["strengths"])

    with col2:

        with st.container(border=True):
            st.subheader("📈 Areas to Improve")
            st.write(summary["improvements"])

    st.subheader("Recommended Next Steps")
    st.write(summary["recommendation"])

    st.divider()

    # PERFORMANCE

    st.subheader("Your Performance")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Score",
            f"{total_score}/{max_score}"
        )

    with col2:
        st.metric(
            "Percentage",
            f"{percentage:.1f}%"
        )

    with col3:
        st.metric(
            "Questions",
            len(st.session_state.questions)
        )

    # CHART

    st.subheader("Question-wise Performance")

    chart_data = {
        "Question": [
            f"Q{i + 1}"
            for i in range(len(st.session_state.scores))
        ],
        "Score": st.session_state.scores
    }

    st.bar_chart(
        chart_data,
        x="Question",
        y="Score",
        y_label="Score out of 5"
    )

    st.subheader("Performance Progress")

    st.progress(percentage / 100)

    if percentage >= 80:

        st.success("Excellent performance!")

    elif percentage >= 50:

        st.info("Good attempt! Keep practising.")

    else:

        st.warning("Keep practising to improve.")

    st.divider()

    # INDIVIDUAL FEEDBACK

    st.subheader("Your AI Answer Feedback")

    for i in range(len(st.session_state.questions)):

        result = st.session_state.feedback[i]

        with st.expander(f"Question {i + 1}"):

            st.write("**Question:**")
            st.write(st.session_state.questions[i])

            st.write("**Your Answer:**")
            st.write(st.session_state.answers[i])

            st.write(
                "**Score:**",
                st.session_state.scores[i],
                "/ 5"
            )

            st.write("**AI Feedback:**")
            st.info(result["feedback"])

            st.write("**Missing Concepts:**")
            st.write(result["missing_points"])

            st.write("**Improved Answer:**")
            st.success(result["improved_answer"])

    st.divider()

    if st.button("Start New Interview"):

        st.session_state.saved = False
        st.session_state.interview_summary = None
        st.session_state.answer_submitted = False

        st.session_state.page = "home"
        st.session_state.nav_choice = "Home"

        st.rerun()


# INTERVIEW HISTORY PAGE

if st.session_state.page == "history":

    st.title("📚 Interview History")

    records = get_interviews()

    if len(records) == 0:

        st.info("No interview history found.")

    else:

        for record in records:

            with st.container(border=True):

                st.subheader(f"Interview #{record[0]}")

                st.write("Name:", record[1])
                st.write("Subject:", record[2])
                st.write("Difficulty:", record[3])
                st.write("Score:", record[4])

                st.write(
                    "Percentage:",
                    f"{record[5]:.1f}%"
                )


# ABOUT PAGE

if st.session_state.page == "about":

    st.title("About AI Mock Interviewer")

    st.write(
        "AI Mock Interviewer is an AI-powered "
        "interview practice application."
    )

    st.subheader("Features")

    st.markdown("""
    - 225 question bank
    - Multiple subjects
    - Different difficulty levels
    - AI-based answer evaluation
    - Detailed answer feedback
    - Improved sample answers
    - Overall AI interview summary
    - Strengths and improvement analysis
    - Question-wise performance chart
    - Performance dashboard
    - Interview history using SQLite
    """)

    st.subheader("Technology Used")

    st.markdown("""
    - Python
    - Streamlit
    - Ollama
    - Llama 3.2
    - SQLite
    """)
















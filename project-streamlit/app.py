"""
SMART QUIZ CONDUCTOR
TODO: change this line to your project name

Run (terminal inside the project-streamlit folder):
    streamlit run app.py

This boilerplate already works: you type something, click Add, and it shows a list.
Keep the 7-part structure, and replace the example parts with YOUR idea.
"""

import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Smart Quiz Application",
    page_icon="🧠",
    layout="centered"
)

# Quiz title
st.title("🧠 Smart Quiz Application")
st.write("Welcome! Test your knowledge with an interactive quiz.")

# Subject selection
subject = st.selectbox(
    "Choose your subject:",
    ["Python", "Computer Science", "General Knowledge"]
)

# Questions for each subject
quiz_data = {
    "Python": [
        {
            "question": "Which keyword is used to define a function in Python?",
            "options": ["function", "def", "fun", "define"],
            "answer": "def"
        },
        {
            "question": "Which data type is used to store True or False?",
            "options": ["int", "str", "bool", "float"],
            "answer": "bool"
        },
        {
            "question": "Which symbol is used for comments in Python?",
            "options": ["//", "#", "/*", "--"],
            "answer": "#"
        }
    ],

    "Computer Science": [
        {
            "question": "What does CPU stand for?",
            "options": [
                "Central Processing Unit",
                "Computer Personal Unit",
                "Central Program Utility",
                "Control Processing User"
            ],
            "answer": "Central Processing Unit"
        },
        {
            "question": "Which of these is an input device?",
            "options": ["Monitor", "Printer", "Keyboard", "Speaker"],
            "answer": "Keyboard"
        },
        {
            "question": "Which language is commonly used for web page structure?",
            "options": ["Python", "HTML", "C", "Java"],
            "answer": "HTML"
        }
    ],

    "General Knowledge": [
        {
            "question": "What is the capital of India?",
            "options": ["Mumbai", "New Delhi", "Chennai", "Kolkata"],
            "answer": "New Delhi"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["Earth", "Venus", "Mars", "Jupiter"],
            "answer": "Mars"
        },
        {
            "question": "How many days are there in a leap year?",
            "options": ["365", "366", "364", "360"],
            "answer": "366"
        }
    ]
}

# Initialize session state
if "submitted" not in st.session_state:
    st.session_state.submitted = False

if "answers" not in st.session_state:
    st.session_state.answers = {}

# Reset quiz if subject changes
if "previous_subject" not in st.session_state:
    st.session_state.previous_subject = subject

if st.session_state.previous_subject != subject:
    st.session_state.answers = {}
    st.session_state.submitted = False
    st.session_state.previous_subject = subject

questions = quiz_data[subject]

st.divider()
st.subheader(f"{subject} Quiz")

# Display questions
for i, q in enumerate(questions):

    st.write(f"**Question {i + 1}: {q['question']}**")

    selected_answer = st.radio(
        "Choose your answer:",
        q["options"],
        key=f"{subject}_question_{i}"
    )

    st.session_state.answers[i] = selected_answer

# Submit button
if st.button("Submit Quiz"):

    score = 0

    for i, q in enumerate(questions):
        if st.session_state.answers.get(i) == q["answer"]:
            score += 1

    st.session_state.score = score
    st.session_state.submitted = True

# Display result
if st.session_state.submitted:

    st.divider()
    st.subheader("🎉 Your Quiz Result")

    score = st.session_state.score
    total = len(questions)

    st.metric("Your Score", f"{score}/{total}")

    if score == total:
        st.success("Excellent! You answered all questions correctly!")
    elif score >= 2:
        st.info("Good job! Keep practising.")
    else:
        st.warning("Keep learning. You can improve!")

    st.write("### Answer Review")

    for i, q in enumerate(questions):

        user_answer = st.session_state.answers.get(i)

        st.write(f"**Question {i + 1}: {q['question']}**")
        st.write(f"Your answer: {user_answer}")
        st.write(f"Correct answer: {q['answer']}")

        if user_answer == q["answer"]:
            st.success("Correct!")
        else:
            st.error("Incorrect!")

    if st.button("Restart Quiz"):
        st.session_state.answers = {}
        st.session_state.submitted = False
        st.rerun()


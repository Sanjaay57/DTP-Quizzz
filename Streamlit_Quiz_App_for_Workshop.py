import streamlit as st
from random import shuffle

# =====================
# CONFIG
# =====================
ADMIN_PASSWORD = "admin123"  # Change this to your secure password

# Participants mapping: District -> Name
DISTRICT_PARTICIPANTS = {
    "Ariyalur": "Ms. Priya",
    "Chengalpattu": "Ms. Sudha",
    "Chennai": "Ms. Preethi",
    "CoAE": "Ms. Ishwarya",
    "Coimbatore": "Ms. Gowri",
    "Cuddalore": "Ms. Kiruthiga",
    "Dharmapuri": "Mr. Prabagaran",
    "Dindigul": "Ms. Kavipriya",
    "Erode": "Ms. Lakshme K P",
    "Kallakurichi": "Mr. Jayabalan S",
    "Kancheepuram": "Ms. Saranya",
    "Kanyakumari": "Ms. Vallivel",
    "Karur": "Mr. Premkumar J",
    "Krishnagiri": "Mr. Yuvaraj .c",
    "Madurai": "Mr. Ariharan A",
    "Mayiladuthurai": "Mr. Anandha Velan",
    "Nagapattinam": "Ms. Keerthika",
    "Namakkal": "Ms. Thiripurasundari B",
    "Perambalur": "Ms. Ranjitham R",
    "Pudukottai": "Ms. Vishwa",
    "Ramanathapuram": "Mr. Francis Marcus",
    "Ranipet": "Ms. Meera S",
    "Salem": "Mr. Sathesh R",
    "Sivagangai": "Mr. Naveen B",
    "Tenkasi": "Ms. Mageswari M",
    "Thanjavur": "Mr. Dhanaselvam. A",
    "The Nilgiris": "Ms. Tajunnisa",
    "Theni": "Ms. Gowsalya",
    "Thoothukudi": "Ms. Gayathri",
    "Tiruchirapalli": "Mr. Vasuki",
    "Tirunelveli": "Ms. Agnes mary",
    "Tirupathur": "Mr. Sanjive Kumar",
    "Tiruppur": "Ms. Kalpana",
    "Tiruvallur": "Ms. Tamilarasi V",
    "Tiruvannamalai": "Mr. Vignesh",
    "Tiruvarur": "Ms. Infanta Joselin Preethi",
    "Vellore": "Mr. Karthik",
    "Villupuram": "Mr. Arul",
    "Virudhunagar": "Mr. Rajkumar K",
    "State Model School": "Ms Harita"
}

# =====================
# QUESTIONS LIST
# =====================
QUESTIONS = [
    # Beginner Level
    {"q": "Which formula returns the number of characters (including spaces) in a cell?",
     "options": ["COUNT", "LEN", "COUNTA", "LENGTH"], "answer": "LEN"},
    {"q": "What is the result of =ROUND(25.678,2)?",
     "options": ["25.6", "25.67", "25.68", "26"], "answer": "25.68"},
    {"q": "You need to highlight marks less than 40 in red. Which feature will you use?",
     "options": ["Data Validation", "Conditional Formatting", "Filter", "Protect Sheet"], "answer": "Conditional Formatting"},
    {"q": "Which function will join 'Ravi' in A1 and 'Kumar' in B1 into one cell as 'Ravi Kumar'?",
     "options": ["CONCATENATE(A1,B1)", "CONCATENATE(A1,' ',B1)", "JOIN(A1,B1)", "TEXTJOIN(A1,B1)"], "answer": "CONCATENATE(A1,' ',B1)"},
    {"q": "Which function will count how many times 'NEET' appears in A1:A50?",
     "options": ["COUNT(A1:A50,'NEET')", "COUNTA(A1:A50,'NEET')", "COUNTIF(A1:A50,'NEET')", "COUNTBLANK(A1:A50,'NEET')"], "answer": "COUNTIF(A1:A50,'NEET')"},
    {"q": "What does the function =LOWER('GoOgLe ShEeTs') return?",
     "options": ["GOOGLE SHEETS", "google sheets", "Google Sheets", "error"], "answer": "google sheets"},
    {"q": "Which formula will give you the current date only (without time)?",
     "options": ["TIME()", "DATE()", "NOW()", "TODAY()"], "answer": "TODAY()"},
    {"q": "You have numbers stored as text in a column (left-aligned). Which feature can convert them into actual numbers?",
     "options": ["Data → Split text to columns", "Format → Number", "Data → Validation", "Tools → Protect Sheet"], "answer": "Format → Number"},
    {"q": "In Google Sheets, what does the Fill Handle (small square at the corner of a cell) do?",
     "options": ["Moves the cell", "Copies or extends a series/formula", "Locks the cell", "Deletes data"], "answer": "Copies or extends a series/formula"},
    {"q": "Which function returns the smallest number in a range?",
     "options": ["MIN", "MAX", "SMALL", "LEAST"], "answer": "MIN"},
    # Intermediate Level (add remaining questions similarly...)
]

# =====================
# SESSION STATE INIT
# =====================
if "user_name" not in st.session_state:
    st.session_state.user_name = None
if "joined" not in st.session_state:
    st.session_state.joined = False
if "answers" not in st.session_state:
    st.session_state.answers = {}
if "current_q" not in st.session_state:
    st.session_state.current_q = 0
if "admin" not in st.session_state:
    st.session_state.admin = False
if "quiz_started" not in st.session_state:
    st.session_state.quiz_started = False

# =====================
# ADMIN LOGIN
# =====================
st.sidebar.title("Admin Login")
admin_pass = st.sidebar.text_input("Enter Admin Password", type="password")
if admin_pass == ADMIN_PASSWORD:
    st.session_state.admin = True
    st.sidebar.success("Admin Access Granted ✅")

# =====================
# PARTICIPANT LOGIN
# =====================
st.title("Workshop Quiz")

if not st.session_state.admin:
    district = st.selectbox("Select your District", list(DISTRICT_PARTICIPANTS.keys()))
    name = DISTRICT_PARTICIPANTS[district]
    st.write(f"Your Name: **{name}**")

    if st.button("Join Quiz"):
        st.session_state.user_name = name
        st.session_state.joined = True
        st.success("Waiting for Admin to start the quiz...")

# =====================
# ADMIN CONTROLS
# =====================
if st.session_state.admin:
    st.subheader("Participants Joined:")
    st.write([p for p in DISTRICT_PARTICIPANTS.values() if p])  # you can make dynamic
    if st.button("Start Quiz for Everyone"):
        st.session_state.quiz_started = True
        st.success("Quiz Started!")

# =====================
# QUIZ DISPLAY
# =====================
if st.session_state.joined and st.session_state.quiz_started:
    q_index = st.session_state.current_q
    question = QUESTIONS[q_index]
    
    st.write(f"**Question {q_index+1}: {question['q']}**")
    selected_option = st.radio("Select your answer:", question["options"], key=q_index)

    if st.button("Submit Answer"):
        if selected_option == question["answer"]:
            st.success("Correct ✅")
        else:
            st.error(f"Wrong ❌ Correct Answer: {question['answer']}")
        st.session_state.answers[q_index] = selected_option
        st.session_state.current_q += 1
        if st.session_state.current_q >= len(QUESTIONS):
            st.success("You have completed the quiz!")

# =====================
# SHOW TOTAL MARKS TO ADMIN
# =====================
if st.session_state.admin and st.session_state.quiz_started:
    if st.button("Show All Scores"):
        scores = {}
        # In real-time, you need backend storage. Here we simulate
        # For demo, let's assume each participant got 1 mark per correct answer
        st.write("Scores (Simulation)")
        for name in DISTRICT_PARTICIPANTS.values():
            scores[name] = "Total Marks Hidden"  # Real system: retrieve from DB
        st.write(scores)

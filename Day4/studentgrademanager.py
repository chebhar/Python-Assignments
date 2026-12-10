
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #f3eaff, #eaf4ff);
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
}

.hero {
    background: linear-gradient(120deg, #6546d7, #4388e8);
    padding: 30px;
    border-radius: 18px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
    box-shadow: 0 6px 18px rgba(80, 70, 180, 0.2);
}

.hero h1 {
    color: white;
    font-size: 38px;
    margin-bottom: 5px;
}

.hero p {
    color: #eeeeff;
    font-size: 17px;
}

.section-title {
    color: #49368e;
    font-size: 24px;
    font-weight: bold;
    margin-top: 15px;
    margin-bottom: 15px;
}

div[data-testid="stForm"] {
    background: white;
    padding: 25px;
    border: 1px solid #e4dcfa;
    border-radius: 16px;
    box-shadow: 0 4px 15px rgba(70, 50, 130, 0.08);
}

div[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border-left: 5px solid #7955dc;
    box-shadow: 0 4px 15px rgba(70, 50, 130, 0.10);
}

div[data-testid="stMetricLabel"] {
    color: #6552a5;
    font-weight: bold;
}

div[data-testid="stMetricValue"] {
    color: #49368e;
    font-size: 32px;
}

.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(90deg, #6849d8, #4388e8);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 22px;
    font-weight: bold;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    color: white;
    border: 1px solid #6849d8;
}

div[data-testid="stTable"] {
    background: white;
    border-radius: 12px;
    padding: 10px;
    border: 1px solid #e4dcfa;
}

</style>
""", unsafe_allow_html=True)


# Initialize student list
if "students" not in st.session_state:
    st.session_state.students = []


# Function 1: Calculate Grade
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Application Header
st.markdown("""
<div class="hero">
    <h1>🎓 Student Grade Manager</h1>
    <p>Track student performance and manage class results effortlessly!</p>
</div>
""", unsafe_allow_html=True)


# Function 2: Add Student
st.markdown(
    '<div class="section-title">📝 Add New Student</div>',
    unsafe_allow_html=True
)

with st.form("add_student", clear_on_submit=True):
    name = st.text_input("Student Name", placeholder="Enter student name")

    mark = st.number_input(
        "Student Mark",
        min_value=0.0,
        max_value=100.0,
        step=1.0
    )

    submit = st.form_submit_button("➕ Add Student")

    if submit:
        if name.strip() == "":
            st.error("Please enter student name.")
        else:
            grade = get_grade(mark)

            st.session_state.students.append(
                [name, mark, grade]
            )

            st.success("Student added successfully!")


# Function 3: Show Results
if st.session_state.students:

    st.markdown(
        '<div class="section-title">📊 Student Results</div>',
        unsafe_allow_html=True
    )

    student_data = []

    for student in st.session_state.students:
        student_data.append({
            "Name": student[0],
            "Mark": round(student[1], 2),
            "Grade": student[2]
        })

    st.table(student_data)

    # Calculate class statistics
    marks = []

    for student in st.session_state.students:
        marks.append(student[1])

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    # Display colourful metric cards
    st.markdown(
        '<div class="section-title">🏆 Class Performance</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("📈 Class Average", round(average, 2))
    col2.metric("🥇 Highest Mark", highest)
    col3.metric("📉 Lowest Mark", lowest)

else:
    st.info("👋 No students added yet. Start by adding your first student!")

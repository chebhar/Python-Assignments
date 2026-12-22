
import streamlit as st
import requests

st.set_page_config(
    page_title="TN Agriculture Schemes",
    page_icon="🌾",
    layout="wide"
)

API_URL = "http://127.0.0.1:8001/ask"

# Session state for storing answers
if "answer" not in st.session_state:
    st.session_state.answer = ""

if "last_question" not in st.session_state:
    st.session_state.last_question = ""


# Custom styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #e8f5e9, #fffde7);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1b5e20, #2e7d32);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.main-header {
    background: linear-gradient(100deg, #1b5e20, #66bb6a);
    padding: 28px;
    border-radius: 16px;
    color: white;
    text-align: center;
}

.main-header h1 {
    color: white;
}

.info-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border-left: 5px solid #43a047;
    margin-top: 15px;
    color: #263238;
}

.stButton button, .stFormSubmitButton button {
    background: #2e7d32;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: bold;
}

.stButton button:hover, .stFormSubmitButton button:hover {
    background: #1b5e20;
    color: white;
}

.footer {
    text-align: center;
    color: #558b2f;
    padding: 25px;
}
</style>
""", unsafe_allow_html=True)


# Sidebar
with st.sidebar:

    st.markdown("# 🌾 TN Agriculture Scheme Assistant")
    st.markdown("### Welcome!")
    st.write(
        "Explore Tamil Nadu Government "
        "Agriculture Schemes and understand "
        "their benefits."
    )

    st.divider()

    st.caption("Tamil Nadu Agriculture Schemes RAG Assistant")


# Main header
st.markdown("""
<div class="main-header">
    <h1>🌱 Tamil Nadu Agriculture Schemes</h1>
    <p>Your assistant for agricultural schemes, subsidies and benefits</p>
</div>
""", unsafe_allow_html=True)

st.write("")

st.markdown("## 💬 Ask the Agriculture Assistant")
st.write("Enter your question below to explore relevant government schemes.")


# Question form: clears automatically after submission
with st.form("question_form", clear_on_submit=True):

    question = st.text_input(
        "Your question",
        placeholder="Example: What subsidies are available for farmers?"
    )

    submitted = st.form_submit_button(
        "🔍 Find Schemes",
        use_container_width=True
    )


# Process submitted question
if submitted:

    if question.strip():

        st.session_state.last_question = question

        with st.spinner("🌱 Searching agriculture schemes..."):

            try:
                response = requests.post(
                    API_URL,
                    json={"question": question},
                    timeout=180
                )

                response.raise_for_status()

                result = response.json()

                st.session_state.answer = result["answer"]

            except requests.exceptions.RequestException as error:
                st.session_state.answer = ""
                st.error(f"Unable to connect to the API: {error}")

    else:
        st.warning("Please enter a question.")


# Display answer
if st.session_state.answer:

    st.markdown("---")

    st.markdown("### 🌾 Here's what I found")

    st.markdown(
        f"**Your question:** {st.session_state.last_question}"
    )

    st.markdown(
        f'<div class="info-card">{st.session_state.answer}</div>',
        unsafe_allow_html=True
    )


# Footer
st.markdown("""
<div class="footer">
    🌾 Empowering Farmers Through Information  
</div>
""", unsafe_allow_html=True)

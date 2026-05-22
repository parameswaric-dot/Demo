import streamlit as st

st.set_page_config(page_title="Career Guidance Chatbot")

st.title("🎓 Career Guidance Chatbot")

st.write("Tell me your interests, and I will suggest careers!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
prompt = st.chat_input("Enter your interests...")

if prompt:

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    # Simple career suggestion logic
    response = ""

    prompt_lower = prompt.lower()

    if "coding" in prompt_lower or "computer" in prompt_lower:
        response = """
        💻 Suggested Careers:
        - Software Engineer
        - Data Scientist
        - AI Engineer
        - Cybersecurity Analyst
        """

    elif "biology" in prompt_lower or "doctor" in prompt_lower:
        response = """
        🩺 Suggested Careers:
        - Doctor
        - Pharmacist
        - Biotechnologist
        - Medical Researcher
        """

    elif "drawing" in prompt_lower or "design" in prompt_lower:
        response = """
        🎨 Suggested Careers:
        - Graphic Designer
        - UI/UX Designer
        - Animator
        - Fashion Designer
        """

    elif "business" in prompt_lower or "marketing" in prompt_lower:
        response = """
        📈 Suggested Careers:
        - Business Analyst
        - Marketing Manager
        - Entrepreneur
        - Financial Advisor
        """

    else:
        response = """
        🌟 Suggested Careers:
        - Teacher
        - Consultant
        - Content Creator
        - Public Relations Specialist
        """

    # Display bot response
    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )
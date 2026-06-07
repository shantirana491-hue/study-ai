import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Streamlit configuration
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Study Assistant")
st.markdown("*Get creative and innovative explanations for any concept*")

# Initialize session state for chat history
if "messages" in st.session_state:
    pass
else:
    st.session_state.messages = []

# System prompt for the AI
SYSTEM_PROMPT = """You are an innovative AI Study Assistant designed to help students understand complex concepts. 

Your approach:
1. Explain concepts in clear, simple language first
2. Use real-world analogies and examples
3. Break down complex ideas into digestible parts
4. Provide multiple perspectives and approaches to understanding
5. Encourage critical thinking with follow-up questions
6. Adapt explanations based on the student's understanding level
7. Use visual descriptions when helpful (describe diagrams, flowcharts, etc.)
8. Connect new concepts to prior knowledge when possible

Always:
- Be encouraging and supportive
- Avoid jargon unless necessary, and explain it when you do use it
- Provide examples and practice questions when relevant
- Summarize key points at the end
- Suggest alternative ways to think about the concept"""

# Sidebar for settings
with st.sidebar:
    st.header("⚙️ Settings")
    
    model_choice = st.selectbox(
        "Select Model",
        ["gpt-4", "gpt-3.5-turbo"],
        help="Choose which OpenAI model to use"
    )
    
    temperature = st.slider(
        "Creativity Level",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="Higher = more creative, Lower = more factual"
    )
    
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask me anything you want to understand...")

if user_input:
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("🤔 Thinking of creative ways to explain..."):
            try:
                # Create messages for API call
                messages = [{"role": "system", "content": SYSTEM_PROMPT}]
                messages.extend(st.session_state.messages[:-1])  # Exclude current user message for context
                messages.append({"role": "user", "content": user_input})
                
                # Call OpenAI API
                response = client.chat.completions.create(
                    model=model_choice,
                    messages=messages,
                    temperature=temperature,
                    max_tokens=2000,
                    top_p=0.9,
                )
                
                assistant_message = response.choices[0].message.content
                
                # Display response
                st.markdown(assistant_message)
                
                # Add assistant message to history
                st.session_state.messages.append(
                    {"role": "assistant", "content": assistant_message}
                )
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.info("Make sure you have set your OpenAI API key in the .env file")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center'>
    <small>🎓 Study smarter, not harder | Powered by OpenAI</small>
    </div>
    """,
    unsafe_allow_html=True
)

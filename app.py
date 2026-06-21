import streamlit as st
import os
from google import genai

# Page Configuration
st.set_page_config(page_title="Personal AI Content Assistant", layout="wide")

# Sidebar Layout
st.sidebar.title("AI Content Assistant")
st.sidebar.markdown("Choose a task below:")
task = st.sidebar.selectbox(
    "Select Task",
    ['Draft Email', 'Write Viral Tweet', 'Create Blog Outline']
)

# Main Content
st.title(f"🚀 {task}")

# Topic Input
topic = st.text_input("Enter Topic", placeholder="e.g., Remote Work Productivity")

# Tone Selection
tone = st.selectbox(
    "Select Tone",
    ['Professional', 'Casual', 'Witty', 'Informative', 'Persuasive']
)

# Initialize Google GenAI Client
# We'll use an environment variable for the API key
api_key = os.getenv("GOOGLE_API_KEY")
client = None
if api_key:
    client = genai.Client(api_key=api_key)
else:
    st.warning("Please set the GOOGLE_API_KEY environment variable.")

# Placeholder for integration logic
if st.button("Generate Content"):
    if not api_key:
        st.error("API Key is missing!")
    elif not topic:
        st.error("Please enter a topic!")
    else:
        with st.spinner("Generating..."):
            try:
                if task == 'Draft Email':
                    prompt = f"Write a professional email about {topic}. The tone should be {tone.lower()}."
                elif task == 'Write Viral Tweet':
                    prompt = f"Write a viral tweet about {topic} including relevant hashtags. The tone should be {tone.lower()}."
                elif task == 'Create Blog Outline':
                    prompt = f"Create a comprehensive blog post outline about {topic}. The tone should be {tone.lower()}."
                else:
                    prompt = f"Write a {task.lower()} about {topic} in a {tone.lower()} tone."
                
                response = client.models.generate_content(
                    model="gemini-2.0-flash",
                    contents=prompt
                )
                st.subheader("Generated Content:")
                st.write(response.text)
            except Exception as e:
                st.error(f"An error occurred: {e}")

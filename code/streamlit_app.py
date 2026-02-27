import streamlit as st
import csv
from typing import Dict

# Import chatbot classes from chatbot_demo
from chatbot_demo import RoleClassifier, ChatbotRouter

# Page config
st.set_page_config(page_title="ROLE-BASED CHATBOT ROUTING SYSTEM ", page_icon="🏢", layout="wide")

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'role' not in st.session_state:
    st.session_state.role = None
if 'context' not in st.session_state:
    st.session_state.context = {}
if 'classifier' not in st.session_state:
    st.session_state.classifier = RoleClassifier()
if 'router' not in st.session_state:
    st.session_state.router = ChatbotRouter()

# Header
st.title("🏢 ROLE-BASED CHATBOT ROUTING SYSTEM ")

# Sidebar for role selection
with st.sidebar:
    st.header("User Profile")
    
    # Role selection
    lead_type = st.selectbox(
        "Select Lead Type:",
        ["Buyer", "Channel Partner", "Site Visit", "Enquiry"]
    )
    
    # Classify role
    role = st.session_state.classifier.classify(lead_type)
    
    # User details
    name = st.text_input("Name:", value="User")
    phone = st.text_input("Phone:", value="+91-XXXXXXXXXX")
    
    # Update context
    st.session_state.context = {
        'name': name,
        'phone': phone,
        'role': role
    }
    st.session_state.role = role
    
    st.divider()
    st.info(f"**Classified Role:** {role}")
    
    # Clear chat button
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Main chat interface
st.subheader(f"Chat as: {st.session_state.role}")

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Type your message..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get bot response
    response = st.session_state.router.route(
        st.session_state.role,
        prompt,
        st.session_state.context
    )
    
    # Add bot response
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)

# Footer
st.divider()
st.caption("Task Titan - Role-Based Lead Classification & Chatbot System")

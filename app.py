import streamlit as st
import google.generativeai as genai
from PyPDF2 import PdfReader

# --- PAGE CONFIG ---
st.set_page_config(page_title="InsightEngine AI", page_icon="📈", layout="centered")

# --- CUSTOM UI STYLING (Sidebar Font & Chat Centering) ---
st.markdown("""
    <style>
    /* Increase Sidebar Font Size */
    [data-testid="stSidebar"] {
        font-size: 1.1rem;
    }
    
    /* Make Prompt Field Larger & centered */
    .stChatInputContainer {
        padding-bottom: 2rem;
        max-width: 1000px;
        margin: 0 auto;
    }

    /* Remove extra padding at the top */
    .block-container {
        padding-top: 2rem;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR (Reordered: Files first, then API) ---
with st.sidebar:
    # 1. Files Section at the top
    st.subheader("📁 Documents")
    uploaded_file = st.file_uploader("Upload PDF for analysis", type="pdf")
    
    st.divider()
    
    # 2. API Section with specific instruction
    api_key = st.text_input(
        "API Key", 
        type="password", 
        help="Press Enter after pasting API key.",
        placeholder="Paste key & press Enter"
    )
    

# --- MAIN INTERFACE ---
st.title("📈 InsightEngine AI")

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- CHAT LOGIC ---
# Using st.chat_input which is the standard "GPT-like" centered field
if prompt := st.chat_input("Ask a question about your file..."):
    
    # Check if API Key exists
    if not api_key:
        st.error("Error: API Key is missing. Please paste it in the sidebar and press Enter.")
        st.stop()

    # Display User Message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Configure Gemini
    try:
        genai.configure(api_key=api_key)
        # Using Gemini 2.5 Flash as discussed for 2025 stability
        model = genai.GenerativeModel('gemini-2.5-flash') 
        
        # Extract PDF content
        context = ""
        if uploaded_file:
            reader = PdfReader(uploaded_file)
            content_list = [page.extract_text() for page in reader.pages if page.extract_text()]
            context = "\n".join(content_list)
            context = f"\n\nCONTEXT FROM UPLOADED FILE:\n{context[:15000]}"

        full_prompt = f"System: You are a professional AI assistant. Use the following context if relevant to answer the user.\n{context}\n\nUser: {prompt}"

        # Generate Response
        with st.chat_message("assistant"):
            with st.spinner("Processing..."):
                response = model.generate_content(full_prompt)
                st.markdown(response.text)
                st.session_state.messages.append({"role": "assistant", "content": response.text})
                
    except Exception as e:
        if "404" in str(e):
            st.error("Model Error: Try changing the model name to 'gemini-2.5-flash' or 'gemini-2.5-pro' in the code.")
        else:
            st.error(f"Logic Error: {e}")
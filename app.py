import streamlit as st
from google import genai
import PIL.Image
import json

# --- 1. CONFIGURATION & STYLING ---
st.set_page_config(page_title="Pro Cheque Scanner", layout="wide", initial_sidebar_state="collapsed")

# Custom Mesmerizing Glassmorphism UI
st.markdown("""
    <style>
    .stApp { background: radial-gradient(circle at 50% 50%, #0f172a 0%, #1e293b 100%); }
    [data-testid="stSidebar"] { display: none; }
    div[data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 20px; border-radius: 12px; backdrop-filter: blur(15px);
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
    }
    .main-title { text-align: center; color: #38bdf8; font-weight: 800; font-size: 3rem; margin-bottom: 2rem; }
    </style>
    """, unsafe_allow_html=True)

# Update to the 2026 Model Name to fix the 404 Error
MODEL_NAME = "gemini-2.5-flash" 
client = genai.Client(api_key="AIzaSyDiwZ3MqJ5T3N2qKhOEv9iP2qlEC_W1JTw")

# --- 2. AUTHENTICATION SYSTEM ---
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

def show_login():
    _, col, _ = st.columns([1, 1.2, 1])
    with col:
        st.markdown("<h1 style='text-align: center; color: white;'>🏦 Access Portal</h1>", unsafe_allow_html=True)
        user = st.text_input("Username", placeholder="Username", label_visibility="collapsed")
        pwd = st.text_input("Password", type="password", placeholder="Password", label_visibility="collapsed")
        if st.button("SIGN IN", use_container_width=True):
            if user == "admin" and pwd == "1234":
                st.session_state['logged_in'] = True
                st.rerun()
            else:
                st.error("Invalid credentials provided.")

# --- 3. MAIN APPLICATION ---
def main_app():
    st.markdown("<h1 class='main-title'>✨ AI Cheque Intelligence</h1>", unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("", type=['jpg', 'png', 'jpeg'])

    if uploaded_file:
        img = PIL.Image.open(uploaded_file)
        
        col_img, col_data = st.columns([1, 1.2])
        with col_img:
            st.image(img, caption="Document Preview", use_container_width=True)
        
        with col_data:
            if st.button("🚀 EXECUTE FULL ANALYSIS", use_container_width=True):
                with st.spinner("Decoding document..."):
                    try:
                        # Strictly instructing the AI to return data for our boxes
                        prompt = """Extract exactly these 3 fields from the cheque:
                        1. payee: The name written after 'Pay'.
                        2. words: The amount written in English words.
                        3. numbers: The numerical amount in digits.
                        Return ONLY valid JSON like this: 
                        {"payee": "Name", "words": "Amount in words", "numbers": "123.00"}"""
                        
                        response = client.models.generate_content(model=MODEL_NAME, contents=[prompt, img])
                        
                        # Fixes the 'blank space' issue by cleaning the AI output
                        raw_json = response.text.strip().replace('```json', '').replace('```', '')
                        data = json.loads(raw_json)

                        st.markdown("### 📋 Verification Dashboard")
                        # Three separate boxes for the data
                        st.metric("👤 Payee Name", data.get("payee", "N/A"))
                        st.metric("✍️ Amount in Words", data.get("words", "N/A"))
                        st.metric("🔢 Amount in Numbers", f"₹ {data.get('numbers', 'N/A')}")
                        
                        st.success("Analysis finalized successfully.")
                    except Exception as e:
                        st.error(f"Analysis failed. Please ensure the image is clear. Error: {e}")

if not st.session_state['logged_in']:
    show_login()
else:
    main_app()
import streamlit as st
import pandas as pd
import os
import sys

# Ensure core module can be imported
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.text_processing import TextProcessor
from core.storage import StorageManager
from core.llm_integration import LLMHandler
from core.voice_input import VoiceInput
from core.voice_output import VoiceOutput

# --- Page Configuration ---
st.set_page_config(page_title="AURA - Voice AI Assistant", layout="wide")

st.title("🎙️ AURA: Advanced Universal Response Assistant")
st.markdown("Your intelligent, voice-activated agentic workflow assistant.")

# --- Initialize Core Components ---
def get_components():
    return {
        'processor': TextProcessor(),
        'storage': StorageManager(filepath=os.path.join(os.path.dirname(__file__), 'data', 'conversation_log.csv')),
        'voice_out': VoiceOutput()
    }

comps = get_components()

# Initialize session state for singletons
if 'llm' not in st.session_state:
    st.session_state.llm = LLMHandler()

voice_in = VoiceInput()

# --- Sidebar Configuration ---
with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input("Gemini API Key", type="password", help="Get your API key from Google AI Studio")
    if api_key:
        success = st.session_state.llm.set_api_key(api_key)
        if success:
            st.success("API Key configured successfully!")
    else:
        st.warning("Please provide a Gemini API Key to use AI features.")
        
    st.markdown("---")
    st.subheader("Data & Analytics")
    if st.button("Toggle Conversation Logs"):
        st.session_state.show_logs = not st.session_state.get('show_logs', False)

# --- Main Interface ---
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Interact with AURA")
    
    # Input selection
    input_method = st.radio("Choose Input Method:", ("Text", "Voice (Microphone)", "Voice (Upload Audio)"))
    user_input = ""
    
    if input_method == "Text":
        with st.form(key='text_input_form'):
            user_input_raw = st.text_input("Type your message here:")
            submit_btn = st.form_submit_button("Send")
            if submit_btn and user_input_raw:
                user_input = user_input_raw
    elif input_method == "Voice (Microphone)":
        st.info("Click the button below and speak into your microphone.")
        if st.button("🎤 Start Recording"):
            with st.spinner("Listening... Please speak now."):
                user_input = voice_in.listen()
                if user_input.startswith("Error:"):
                    st.error(user_input)
                    user_input = ""
                else:
                    st.success(f"You said: {user_input}")
    else:
        uploaded_file = st.file_uploader("Upload an MP3 or WAV file", type=["mp3", "wav"])
        if uploaded_file is not None:
            if st.button("Process Audio"):
                with st.spinner("Transcribing audio file..."):
                    file_extension = uploaded_file.name.split('.')[-1]
                    file_bytes = uploaded_file.read()
                    user_input = voice_in.process_audio_file(file_bytes, file_extension)
                    
                    if user_input.startswith("Error:"):
                        st.error(user_input)
                        user_input = ""
                    else:
                        st.success(f"Transcribed Text: {user_input}")

    # Process Input
    if user_input:
        st.markdown(f"**🗣️ You:** {user_input}")
        
        with st.spinner("Processing..."):
            # 1. Text Processing (Regex, Intent Routing)
            processed_data = comps['processor'].process_text(user_input)
            intent = processed_data['intent']
            
            # Agentic Action Execution (Fetching data conditionally from CSV)
            context_data = None
            if intent == 'show_tasks':
                context_data = comps['storage'].get_past_notes()
            
            # 2. GenAI Integration
            ai_response = st.session_state.llm.generate_response(user_input, intent_context=intent, context_data=context_data)
            
            st.markdown(f"**🤖 AURA:** {ai_response}")
            
            # 3. Basic Agentic Behavior / Extracted info
            with st.expander("🔍 Agentic Analysis Details (Regex & Routing)"):
                st.write(f"**Routed Intent:** `{intent}`")
                st.write(f"**Extracted Emails:** {processed_data['emails']}")
                st.write(f"**Extracted Phones:** {processed_data['phones']}")
                st.write(f"**Extracted Dates:** {processed_data['dates']}")
                st.write(f"**Detected Greetings:** {processed_data['greetings']}")
            
            # 4. Text to Voice Output
            audio_file_path = comps['voice_out'].generate_audio(ai_response)
            if audio_file_path:
                st.audio(audio_file_path, format="audio/mp3", autoplay=True)
            
            # 5. File Storage (CSV Persistence)
            comps['storage'].log_interaction(user_input, intent, ai_response)

with col2:
    if st.session_state.get('show_logs', False):
        st.subheader("📊 Conversation Logs")
        df = comps['storage'].get_logs()
        if not df.empty:
            st.dataframe(df, use_container_width=True)
            
            # Download capability
            csv_data = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download Data as CSV",
                data=csv_data,
                file_name='aura_conversation_logs.csv',
                mime='text/csv',
            )
        else:
            st.info("No logs found yet. Start chatting with AURA!")

from google import genai
import os

class LLMHandler:
    def __init__(self, api_key=None):
        self.client = None
        self.chat = None
        if api_key:
            self.set_api_key(api_key)

    def set_api_key(self, api_key):
        try:
            self.client = genai.Client(api_key=api_key)
            self.chat = self.client.chats.create(model='gemini-2.5-flash')
            return True
        except Exception as e:
            print(f"Error configuring Gemini: {e}")
            return False

    def generate_response(self, text, intent_context=None, context_data=None):
        if not self.client or not self.chat:
            return "Please configure the Gemini API key in the sidebar first."
        
        # Basic Agentic Behavior: Understanding context and conditionally reacting
        system_prompt = ""
        if intent_context == 'show_tasks':
            if context_data:
                notes_str = "\n".join(f"- {note}" for note in context_data)
                system_prompt = f"You are AURA. The user wants to see their tasks or notes. Here are the things they previously saved in the CSV database:\n{notes_str}\n\nAct as a helpful assistant presenting this list nicely to them."
            else:
                system_prompt = "You are AURA. The user wants to see their tasks, but the CSV database is currently empty. Politely inform them that they haven't saved any tasks or notes yet, and ask if they'd like to create some right now."
        elif intent_context == 'save_note':
            system_prompt = "You are AURA. The user wants to save a note. The note will be automatically saved to the CSV log. Simply acknowledge that you have recorded it, and provide a 1-sentence summary of what it was about."
        elif intent_context == 'summarize':
            system_prompt = "You are AURA. The user wants a summary. Provide a concise, clear summary of the user's message."
        else:
            system_prompt = "You are AURA, an Advanced Universal Response Assistant. Provide a helpful and conversational response to the user's query."
            
        full_prompt = f"{system_prompt}\n\nUser Query: {text}"
        
        try:
            response = self.chat.send_message(full_prompt)
            return response.text
        except Exception as e:
            return f"Error communicating with LLM: {str(e)}"

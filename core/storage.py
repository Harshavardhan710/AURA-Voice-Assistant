import csv
import os
import pandas as pd
from datetime import datetime

class StorageManager:
    def __init__(self, filepath='data/conversation_log.csv'):
        # Get absolute path relative to current working directory
        self.filepath = os.path.abspath(filepath)
        os.makedirs(os.path.dirname(self.filepath), exist_ok=True)
        
        # Initialize CSV with headers if it doesn't exist
        if not os.path.exists(self.filepath):
            with open(self.filepath, mode='w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['Timestamp', 'User_Transcript', 'Intent', 'AI_Response'])

    def log_interaction(self, user_text, intent, ai_response):
        """Logs the conversation turn into the CSV file."""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        with open(self.filepath, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([timestamp, user_text, intent, ai_response])
            
    def get_logs(self):
        """Retrieves the logs as a Pandas DataFrame."""
        if os.path.exists(self.filepath):
            return pd.read_csv(self.filepath)
        return pd.DataFrame()

    def get_past_notes(self):
        """Retrieves past saved notes directly from the CSV log."""
        df = self.get_logs()
        if not df.empty and 'Intent' in df.columns:
            # Extract transcripts where the intent was explicitly to save a note
            notes_df = df[df['Intent'] == 'save_note']
            if not notes_df.empty:
                return notes_df['User_Transcript'].tolist()
        return []

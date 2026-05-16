import re
from collections import Counter
from datetime import datetime

class TextProcessor:
    def __init__(self):
        # Regex patterns for various extractions
        self.patterns = {
            'email': r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+',
            'phone': r'\+?\d[\d -]{8,12}\d',
            'date': r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b|\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2}(?:st|nd|rd|th)?(?:, \d{4})?\b',
            'greeting': r'\b(hello|hi|hey|greetings|good morning|good afternoon|good evening)\b',
        }
        
        # Intent patterns mapped to specific categories/commands
        self.intents = {
            'show_tasks': r'\b(show|what are) .* (tasks|to-do|todo)\b',
            'save_note': r'\b(save|create|make) .* (note|memo)\b',
            'summarize': r'\b(summarize|summary|shorten)\b'
        }

    def process_text(self, text):
        """Processes the input text to extract entities and determine intent."""
        results = {
            'emails': re.findall(self.patterns['email'], text),
            'phones': re.findall(self.patterns['phone'], text),
            'dates': re.findall(self.patterns['date'], text, re.IGNORECASE),
            'greetings': re.findall(self.patterns['greeting'], text, re.IGNORECASE),
            'intent': 'general'
        }
        
        # Determine intent using basic filtering and searching
        text_lower = text.lower()
        for intent_name, pattern in self.intents.items():
            if re.search(pattern, text_lower):
                results['intent'] = intent_name
                break
                
        return results

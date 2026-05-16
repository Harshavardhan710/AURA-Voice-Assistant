from gtts import gTTS
import tempfile
import os

class VoiceOutput:
    def __init__(self):
        pass

    def generate_audio(self, text):
        """Generates an MP3 audio file from text using Google TTS."""
        if not text:
            return None
            
        try:
            tts = gTTS(text=text, lang='en')
            # create a temporary mp3 file
            fp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
            tts.save(fp.name)
            return fp.name
        except Exception as e:
            print(f"Failed to generate TTS: {e}")
            return None

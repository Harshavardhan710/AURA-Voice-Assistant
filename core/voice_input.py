import speech_recognition as sr
import os
import tempfile
import imageio_ffmpeg
import subprocess

class VoiceInput:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        
    def listen(self):
        with sr.Microphone() as source:
            print("Adjusting for ambient noise...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            print("Listening...")
            try:
                # Listen for the user's input
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=15)
                print("Recognizing...")
                # Using Google's free Web Speech API
                text = self.recognizer.recognize_google(audio)
                return text
            except sr.WaitTimeoutError:
                return "Error: Listening timed out while waiting for phrase to start."
            except sr.UnknownValueError:
                return "Error: Could not understand the audio. Please try again."
            except sr.RequestError as e:
                return f"Error: Could not request results from Speech Recognition service; {e}"
            except Exception as e:
                return f"Error: {str(e)}"

    def process_audio_file(self, file_bytes, file_extension):
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=f".{file_extension}") as tmp_file:
                tmp_file.write(file_bytes)
                tmp_file_path = tmp_file.name

            wav_path = tmp_file_path
            
            # If it's mp3, convert to wav using imageio_ffmpeg directly
            if file_extension.lower() == 'mp3':
                try:
                    wav_path = tmp_file_path.replace('.mp3', '.wav')
                    ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
                    subprocess.run(
                        [ffmpeg_path, '-y', '-i', tmp_file_path, wav_path],
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                        check=True
                    )
                except Exception as e:
                    return f"Error: Failed to process MP3 file. {e}"

            with sr.AudioFile(wav_path) as source:
                audio_data = self.recognizer.record(source)
                text = self.recognizer.recognize_google(audio_data)

            # Cleanup temporary files
            try:
                if os.path.exists(tmp_file_path):
                    os.remove(tmp_file_path)
                if wav_path != tmp_file_path and os.path.exists(wav_path):
                    os.remove(wav_path)
            except Exception as e:
                print(f"Warning: Could not remove temporary file: {e}")

            return text
            
        except sr.UnknownValueError:
            return "Error: Could not understand the audio in the file. Please try again."
        except sr.RequestError as e:
            return f"Error: Could not request results from Speech Recognition service; {e}"
        except Exception as e:
            return f"Error: {str(e)}"

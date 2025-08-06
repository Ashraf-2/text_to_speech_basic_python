import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 135)  # Speed of speech
engine.setProperty('volume', 0.8)  # Volume level (0.0 to 1.0)
# Change the voice to a different one
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Change to a different voice
# Speak the text
engine.say("Hello, this is a test with a different voice.")
engine.runAndWait()
print("Voice changed and text spoken successfully.")
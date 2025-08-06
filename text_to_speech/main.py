import pyttsx3

def text_to_speech(text, output_file=None):
    engine = pyttsx3.init()

    # set voice properties
    engine.setProperty('rate', 150)  # Speed of speech
    engine.setProperty('volume', 1)  # Volume level (0.0 to 1.0)

    if output_file:
        # Save the speech to a file
        engine.save_to_file(text, output_file)
        engine.runAndWait()
        print(f"Speech saved to {output_file}")
    else:
        # Speak the text
        engine.say(text)
        engine.runAndWait() 

# Example usage
if __name__ == "__main__":
    my_text = "Hello, this is a text-to-speech conversion example."
    text_to_speech(my_text, "output_audio_01.mp3")
    
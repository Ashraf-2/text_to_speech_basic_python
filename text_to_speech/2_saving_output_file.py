import pyttsx3

engine = pyttsx3.init()
poem = "Here Captain! O Father! You’ve fallen cold and dead!"
# Set properties for the engine
engine.setProperty('rate', 130)
engine.setProperty('volume', 0.9)  # Set volume to 90%
# Speak the text and save it to a file
engine.say("This is a speaking test.")
# Save the output to a file
engine.save_to_file(poem, "test_output.mp3")
# Run the engine to process the commands
engine.runAndWait()
print("Test completed and output saved to 'test_output.mp3'.")
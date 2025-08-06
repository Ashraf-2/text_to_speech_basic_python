print("hello world")

import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 100)  # Speed of speech
engine.setProperty('volume', 1)  # Volume level (0.0 to
badhan = "akker rokto onner jeboon, rokktoi huk attar badhon"
ma = "I love you my ma, Razna Bagum, YOu are a great mother, I love you so much"
engine.say(ma)
engine.runAndWait()
print("BADHAN Speech Done Successfully")

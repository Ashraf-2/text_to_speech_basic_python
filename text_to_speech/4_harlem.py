import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 160)  # Speed of speech
engine.setProperty('volume', 1)  # Volume level 
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Set to the first voice
harlem = """
The **Harlem Renaissance** was a period in the **1920s and 1930s** when Black artists, writers, and musicians created amazing works of art. It started in **Harlem, New York**, a neighborhood where many Black people lived. During this time, Black people expressed their culture, history, and struggles through **poetry, music, books, and paintings**.
Jazz music became very popular, and musicians like **Duke Ellington and Louis Armstrong** became famous. Writers such as **Langston Hughes and Zora Neale Hurston** wrote about the lives of Black people in America. Their work helped change how the world saw Black culture. The movement gave Black people **confidence and pride** in their heritage.
The Harlem Renaissance also spoke out against **racism and inequality**. It showed that Black people had talent and intelligence, just like anyone else. White audiences started to enjoy Black music and literature too. Even though the movement slowed down in the 1930s due to the **Great Depression**, its impact lasted for many years. It inspired future civil rights movements and made a lasting mark on American culture.
"""
engine.say(harlem)

engine.save_to_file(harlem, "harlem_renaissance.mp3")

engine.runAndWait()

print("Harlem Renaissance text spoken successfully.")

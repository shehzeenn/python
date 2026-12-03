import pyttsx3
import wikipedia

# Get a 2-sentence summary of a topic
summary = wikipedia.summary("Artificial intelligence", sentences=2)

# Initialize the speech engine
engine = pyttsx3.init()

# Queue the text you want it to speak
engine.say(summary)

# Play the speech and wait until it finishes
engine.runAndWait()
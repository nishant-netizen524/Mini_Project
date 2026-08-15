from gtts import gTTS


text = "Hello Everyone, Welcome to my profile."

tts = gTTS(text=text,lang='en')

tts.save("voice.mp3")
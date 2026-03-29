import text_to_speech
import speech_to_text
import datetime
import webbrowser
import weather

def Action(data):
    user_data=data.lower()

    if "what is your name" in user_data:
        text_to_speech.text_to_speech("My name is Bella")
        return "My name is Bella"

    elif "hello" in user_data or "hi" in user_data:
        text_to_speech.text_to_speech("hey, how can i help you")
        return "hey, how can i help you"

    elif "good morning" in user_data:
        text_to_speech.text_to_speech("good morning to you too")
        return "good morning to you too"

    elif "what is the time now" in user_data:
        current_time=datetime.datetime.now()
        Time=(str)(current_time)+"Hour:",(str)(current_time.minute)+"Minute"
        text_to_speech.text_to_speech(Time)
        return Time

    elif "shutdown" in user_data:
        text_to_speech.text_to_speech("ok sir")
        return 'ok sir'

    elif "play music" in user_data:
        webbrowser.open("https://gaana.com/")
        text_to_speech.text_to_speech("gaana.com is now ready")
        return "gaana.com is now ready"

    elif "youtube " in user_data:
        webbrowser.open("https://youtube.com/")
        text_to_speech.text_to_speech("youtube.com is now ready")
        return "youtube.com is now ready"

    elif "open google" in user_data:
        webbrowser.open("https://google.com/")
        text_to_speech.text_to_speech("google.com is now ready")
        return "google.com is now ready"

    elif "weather" in user_data:
        ans=weather.weather()
        text_to_speech.text_to_speech(ans)
        return ans

    else:
        text_to_speech.text_to_speech("unable to understand")
        return "unable to understand"


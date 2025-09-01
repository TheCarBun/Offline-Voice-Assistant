import speech_recognition as sr
import pyttsx3 as ptts
from datetime import datetime
import time

# --- CONFIG ---
MIC_INDEX = 0
VOICE_INDEX = 1
WAKE_WORD = 'butler'

# --- SETUP ---
recognizer = sr.Recognizer()


def init_tts_engine(rate: int = 200):
    tts = ptts.init(debug=True)
    voices = tts.getProperty('voices')
    tts.setProperty('voice', voices[VOICE_INDEX].id)
    tts.setProperty('rate', rate)
    return tts


def speak(text: str, rate: int = 200, echo: bool = False):
    tts = None
    try:
        tts = init_tts_engine(rate)
        if echo:
            print("Speaking: ", text)
        tts.say(text)
        tts.runAndWait()
        time.sleep(0.3)
    except Exception as e:
        print(f"Error speaking '{text}': {e}")
    finally:
        if tts:
            tts.stop()


def listen_once(timeout=3):
    with sr.Microphone(device_index=MIC_INDEX) as source:
        print("🎙️ Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(source, timeout=timeout)
            return recognizer.recognize_google(audio).lower()

        except sr.UnknownValueError:
            return None
        except sr.WaitTimeoutError:
            return None
        except sr.RequestError as e:
            print(f"API error: {e}")
            return None


def main():
    # Loop to always listen
    print("🎧 Assistant is listening for the wake word...")

    while True:
        try:
            text = listen_once()

            if text == "terminate":
                speak("Terminating sequence.")
                break
            if text is None:
                continue
            print(f"You said: {text}")

            if WAKE_WORD in text:
                speak("Yes, how can I help you?")
                command = listen_once(timeout=5)

                if command:
                    print(f"✅ Command received: {command}")
                    speak(f"You said: {command}")
                else:
                    speak("I didn't catch that. Can you please try again?")
            time.sleep(0.5)

        except KeyboardInterrupt:
            print("\n🛑 Exiting assistant.")
            break


if __name__ == "__main__":
    main()

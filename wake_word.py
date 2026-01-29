import speech_recognition as sr

WAKE_WORD = "hey butler"
STOP_WORD = "stop"


def listen_for_wake_word():
    r = sr.Recognizer()
    mic = sr.Microphone()

    try:
        with mic as source:
            print("🎤 Listening for wake word...")
            r.adjust_for_ambient_noise(source, duration=0.4)

            # 🔥 MOST IMPORTANT FIX
            audio = r.listen(
                source,
                timeout=5,
                phrase_time_limit=3   # 👈 THIS FIXES SECOND-TIME ISSUE
            )

        text = r.recognize_google(audio).lower()
        print("Heard:", text)

        if STOP_WORD in text:
            print("🛑 Stop command detected!")
            return "STOP"

        if WAKE_WORD in text:
            print("✅ Wake word detected!")
            return "WAKE"

    except sr.WaitTimeoutError:
        return None
    except KeyboardInterrupt:
        print("🛑 Stopped by user")
        exit()
    except Exception as e:
        print("Wake error:", e)
        return None

    return None

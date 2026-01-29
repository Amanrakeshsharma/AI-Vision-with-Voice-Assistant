# # from wake_word import listen_for_wake_word
# # from camera import capture_mobile_camera
# # from vision import extract_text
# # from tts import speak
# # from file_picker import browse_image
# # from command import detect_command
# # from llm import clean_ocr_text, explain_line_by_line
# # from image_classifier import classify_image, map_category

# # import speech_recognition as sr
# # import time
# # import threading


# # # =========================
# # # 🧠 GLOBAL FLAGS (CONTROL)
# # # =========================
# # STOP_EXPLAIN = False
# # PAUSE_EXPLAIN = False


# # # =========================
# # # 🧠 CHECK  IF OCR TEXT IS MEANINGFUL
# # # =========================
# # def is_meaningful_text(text):
# #     if not text:
# #         return False
# #     text = text.strip()
# #     if len(text) < 15:
# #         return False
# #     if len(text.split()) < 4:
# #         return False
# #     letters = sum(c.isalpha() for c in text)
# #     if letters / max(len(text), 1) < 0.5:
# #         return False
# #     return True


# # # =========================
# # # 🎤 NORMAL COMMAND LISTENER
# # # =========================
# # def listen_command():
# #     r = sr.Recognizer()
# #     mic = sr.Microphone()
# #     with mic as source:
# #         audio = r.listen(source)
# #     try:
# #         text = r.recognize_google(audio)
# #         print("🗣️ Command:", text)
# #         return text.lower()
# #     except:
# #         return ""


# # # =========================
# # # ✅ YES / NO CONFIRMATION
# # # =========================
# # def listen_yes_no(timeout=4):
# #     r = sr.Recognizer()
# #     mic = sr.Microphone()
# #     try:
# #         with mic as source:
# #             audio = r.listen(source, timeout=timeout, phrase_time_limit=3)
# #         text = r.recognize_google(audio).lower()
# #         print("🗣️ Confirmation:", text)

# #         if any(x in text for x in ["yes", "explain"]):
# #             return True
# #         if any(x in text for x in ["no", "don't explain", "do not explain"]):
# #             return False
# #     except:
# #         pass

# #     return False


# # # =========================
# # # 🎧 BACKGROUND CONTROL LISTENER
# # # =========================
# # def control_listener():
# #     global STOP_EXPLAIN, PAUSE_EXPLAIN

# #     while not STOP_EXPLAIN:
# #         cmd = listen_command()

# #         if "stop butler" in cmd:
# #             STOP_EXPLAIN = True
# #             speak("Okay, stopping explanation.")
# #             break

# #         if "pause butler" in cmd:
# #             PAUSE_EXPLAIN = True
# #             speak("Paused.")

# #         if "resume butler" in cmd:
# #             PAUSE_EXPLAIN = False
# #             speak("Resuming.")

# #         if "don't explain" in cmd or "do not explain" in cmd:
# #             STOP_EXPLAIN = True
# #             speak("Explanation cancelled.")
# #             break


# # # =========================
# # # 🔊 SPEAK WITH CONTROL
# # # =========================
# # def speak_with_control(text):
# #     global STOP_EXPLAIN, PAUSE_EXPLAIN

# #     sentences = text.split(". ")
# #     for line in sentences:
# #         if STOP_EXPLAIN:
# #             break

# #         while PAUSE_EXPLAIN:
# #             time.sleep(0.2)

# #         speak(line)
# #         time.sleep(0.1)


# # # =========================
# # # 🔁 STATE MACHINE
# # # =========================
# # STATE = "WAITING_WAKE"

# # print("🤖 Butler is running... Say 'Hey Butler'")

# # while True:

# #     # 💤 WAIT FOR WAKE WORD
# #     if STATE == "WAITING_WAKE":
# #         if listen_for_wake_word():
# #             STATE = "WAITING_COMMAND"
# #             time.sleep(0.6)

# #     # 🎧 WAIT FOR COMMAND
# #     elif STATE == "WAITING_COMMAND":

# #         speak("How may I help you sir")
# #         command_text = listen_command()
# #         command = detect_command(command_text)

# #         image_path = None

# #         # 📷 CAMERA
# #         if command == "camera":
# #             speak("Capturing image in three")
# #             time.sleep(1)
# #             speak("Two")
# #             time.sleep(1)
# #             speak("One")
# #             time.sleep(0.5)
# #             image_path = capture_mobile_camera()

# #         # 🖼️ BROWSE
# #         elif command == "browse":
# #             speak("Please select an image from your laptop.")
# #             image_path = browse_image()

# #         else:
# #             speak("I did not understand the command.")
# #             STATE = "WAITING_WAKE"
# #             continue

# #         # =========================
# #         # 🧠 IMAGE UNDERSTANDING
# #         # =========================
# #         if image_path:
# #             label, confidence = classify_image(image_path)
# #             category = map_category(label)

# #             print(f"🖼️ Image detected as: {category} ({label}, {confidence:.2f})")
# #             speak(f"This image belongs to {category}")

# #             # ❌ Non-text images → stop here
# #             if category not in ["document image", "code or screen image"]:
# #                 speak("This image does not contain readable text.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             # =========================
# #             # 🔍 OCR
# #             # =========================
# #             raw_text = extract_text(image_path)

# #             if not is_meaningful_text(raw_text):
# #                 speak("The text in this image is not clear enough.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             # 🧼 CLEAN OCR TEXT
# #             clean_text = clean_ocr_text(raw_text)

# #             print("\n===== OCR CLEAN TEXT =====")
# #             print(clean_text)

# #             if not clean_text:
# #                 speak("The text was not clear enough to understand.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             # 🧠 ASK BEFORE EXPLAINING
# #             speak("I have extracted the text. Do you want me to explain it?")
# #             user_choice = listen_yes_no()

# #             if not user_choice:
# #                 speak("Okay, I will not explain.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             # 🔄 RESET FLAGS
# #             STOP_EXPLAIN = False
# #             PAUSE_EXPLAIN = False

# #             speak("Alright, explaining now.")

# #             explanation = explain_line_by_line(clean_text)

# #             print("\n===== SMART EXPLANATION =====")
# #             print(explanation)

# #             # 🎧 START CONTROL THREAD
# #             listener_thread = threading.Thread(
# #                 target=control_listener,
# #                 daemon=True
# #             )
# #             listener_thread.start()

# #             # 🔊 SPEAK WITH CONTROL
# #             speak_with_control(explanation)

# #         time.sleep(0.5)
# #         STATE = "WAITING_WAKE"

# # from wake_word import listen_for_wake_word
# # from camera import capture_mobile_camera
# # from vision import extract_text
# # from tts import speak
# # from file_picker import browse_image
# # from command import detect_command
# # from llm import clean_ocr_text, explain_line_by_line
# # from image_classifier import classify_image, map_category

# # import speech_recognition as sr
# # import time
# # import threading


# # # =========================
# # # 🧠 GLOBAL FLAGS (CONTROL)
# # # =========================
# # STOP_EXPLAIN = False
# # PAUSE_EXPLAIN = False


# # # =========================
# # # 🧠 CHECK IF OCR TEXT IS MEANINGFUL
# # # =========================
# # def is_meaningful_text(text):
# #     if not text:
# #         return False
# #     text = text.strip()
# #     if len(text) < 15:
# #         return False
# #     if len(text.split()) < 4:
# #         return False
# #     letters = sum(c.isalpha() for c in text)
# #     if letters / max(len(text), 1) < 0.5:
# #         return False
# #     return True


# # # =========================
# # # 🧠 CHECK IF IMAGE CONTAINS TEXT AT ALL
# # # (IMPORTANT FIX)
# # # =========================
# # def looks_like_text_image(text):
# #     if not text:
# #         return False

# #     text = text.strip()
# #     letters = sum(c.isalpha() for c in text)
# #     ratio = letters / max(len(text), 1)

# #     if len(text) > 40 and ratio > 0.5:
# #         return True

# #     return False


# # # =========================
# # # 🎤 NORMAL COMMAND LISTENER
# # # =========================
# # def listen_command():
# #     r = sr.Recognizer()
# #     mic = sr.Microphone()
# #     with mic as source:
# #         audio = r.listen(source)
# #     try:
# #         text = r.recognize_google(audio)
# #         print("🗣️ Command:", text)
# #         return text.lower()
# #     except:
# #         return ""


# # # =========================
# # # ✅ YES / NO CONFIRMATION
# # # =========================
# # def listen_yes_no(timeout=4):
# #     r = sr.Recognizer()
# #     mic = sr.Microphone()
# #     try:
# #         with mic as source:
# #             audio = r.listen(source, timeout=timeout, phrase_time_limit=3)
# #         text = r.recognize_google(audio).lower()
# #         print("🗣️ Confirmation:", text)

# #         if any(x in text for x in ["yes", "explain"]):
# #             return True
# #         if any(x in text for x in ["no", "don't explain", "do not explain"]):
# #             return False
# #     except:
# #         pass

# #     return False


# # # =========================
# # # 🎧 BACKGROUND CONTROL LISTENER
# # # =========================
# # def control_listener():
# #     global STOP_EXPLAIN, PAUSE_EXPLAIN

# #     while not STOP_EXPLAIN:
# #         cmd = listen_command()

# #         if "stop butler" in cmd:
# #             STOP_EXPLAIN = True
# #             speak("Okay, stopping explanation.")
# #             break

# #         if "pause butler" in cmd:
# #             PAUSE_EXPLAIN = True
# #             speak("Paused.")

# #         if "resume butler" in cmd:
# #             PAUSE_EXPLAIN = False
# #             speak("Resuming.")

# #         if "don't explain" in cmd or "do not explain" in cmd:
# #             STOP_EXPLAIN = True
# #             speak("Explanation cancelled.")
# #             break


# # # =========================
# # # 🔊 SPEAK WITH CONTROL
# # # =========================
# # def speak_with_control(text):
# #     global STOP_EXPLAIN, PAUSE_EXPLAIN

# #     sentences = text.split(". ")
# #     for line in sentences:
# #         if STOP_EXPLAIN:
# #             break

# #         while PAUSE_EXPLAIN:
# #             time.sleep(0.2)

# #         speak(line)
# #         time.sleep(0.1)


# # # =========================
# # # 🔁 STATE MACHINE
# # # =========================
# # STATE = "WAITING_WAKE"

# # print("🤖 Butler is running... Say 'Hey Butler'")

# # while True:

# #     # 💤 WAIT FOR WAKE WORD
# #     if STATE == "WAITING_WAKE":
# #         if listen_for_wake_word():
# #             STATE = "WAITING_COMMAND"
# #             time.sleep(0.6)

# #     # 🎧 WAIT FOR COMMAND
# #     elif STATE == "WAITING_COMMAND":

# #         speak("How may I help you sir")
# #         command_text = listen_command()
# #         command = detect_command(command_text)

# #         image_path = None

# #         # 📷 CAMERA
# #         if command == "camera":
# #             speak("Capturing image in three")
# #             time.sleep(1)
# #             speak("Two")
# #             time.sleep(1)
# #             speak("One")
# #             time.sleep(0.5)
# #             image_path = capture_mobile_camera()

# #         # 🖼️ BROWSE
# #         elif command == "browse":
# #             speak("Please select an image from your laptop.")
# #             image_path = browse_image()

# #         else:
# #             speak("I did not understand the command.")
# #             STATE = "WAITING_WAKE"
# #             continue

# #         # =========================
# #         # 🧠 IMAGE + OCR FLOW
# #         # =========================
# #         if image_path:

# #             # 🔍 Image classification (informational only)
# #             label, confidence = classify_image(image_path)
# #             category = map_category(label)

# #             print(f"🖼️ Image detected as: {category} ({label}, {confidence:.2f})")
# #             speak(f"This image belongs to {category}")

# #             # 🔍 ALWAYS TRY OCR (KEY FIX)
# #             raw_text = extract_text(image_path)

# #             if not looks_like_text_image(raw_text):
# #                 speak("This image does not contain readable text.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             if not is_meaningful_text(raw_text):
# #                 speak("The text is detected but not clear enough.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             # 🧼 CLEAN OCR TEXT
# #             clean_text = clean_ocr_text(raw_text)

# #             print("\n===== OCR CLEAN TEXT =====")
# #             print(clean_text)

# #             if not clean_text:
# #                 speak("The extracted text could not be understood.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             # 🧠 ASK BEFORE EXPLAINING
# #             speak("I have extracted the text. Do you want me to explain it?")
# #             user_choice = listen_yes_no()

# #             if not user_choice:
# #                 speak("Okay, I will not explain.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             # 🔄 RESET FLAGS
# #             STOP_EXPLAIN = False
# #             PAUSE_EXPLAIN = False

# #             speak("Alright, explaining now.")

# #             explanation = explain_line_by_line(clean_text)

# #             print("\n===== SMART EXPLANATION =====")
# #             print(explanation)

# #             # 🎧 START CONTROL THREAD
# #             listener_thread = threading.Thread(
# #                 target=control_listener,
# #                 daemon=True
# #             )
# #             listener_thread.start()

# #             # 🔊 SPEAK WITH CONTROL
# #             speak_with_control(explanation)

# #         time.sleep(0.5)
# #         STATE = "WAITING_WAKE"






# # from wake_word import listen_for_wake_word
# # from camera import capture_mobile_camera
# # from vision import extract_text
# # from tts import speak
# # from file_picker import browse_image
# # from command import detect_command
# # from llm import clean_ocr_text, explain_line_by_line
# # from image_classifier import classify_image, map_category

# # import speech_recognition as sr
# # import time
# # import threading
# # import re


# # # =========================
# # # 🧠 GLOBAL FLAGS (CONTROL)
# # # =========================
# # STOP_EXPLAIN = False
# # PAUSE_EXPLAIN = False


# # # =========================
# # # 🗣️ MAKE LLM OUTPUT SPEECH FRIENDLY
# # # =========================
# # def make_speech_friendly(text):
# #     if not text:
# #         return text

# #     # remove markdown headings
# #     text = re.sub(r"#+", "", text)

# #     # remove bullet points & numbering
# #     text = re.sub(r"\n\s*\d+\.\s*", ". ", text)
# #     text = re.sub(r"\n\s*-\s*", ". ", text)

# #     # remove extra spaces
# #     text = re.sub(r"\s{2,}", " ", text)

# #     return text.strip()


# # # =========================
# # # 🧠 CHECK IF OCR TEXT IS MEANINGFUL
# # # =========================
# # def is_meaningful_text(text):
# #     if not text:
# #         return False
# #     text = text.strip()
# #     if len(text) < 15:
# #         return False
# #     if len(text.split()) < 4:
# #         return False
# #     letters = sum(c.isalpha() for c in text)
# #     if letters / max(len(text), 1) < 0.5:
# #         return False
# #     return True


# # # =========================
# # # 🧠 CHECK IF IMAGE CONTAINS TEXT
# # # =========================
# # def looks_like_text_image(text):
# #     if not text:
# #         return False

# #     text = text.strip()
# #     letters = sum(c.isalpha() for c in text)
# #     ratio = letters / max(len(text), 1)

# #     if len(text) > 40 and ratio > 0.5:
# #         return True

# #     return False


# # # =========================
# # # 🎤 NORMAL COMMAND LISTENER
# # # =========================
# # def listen_command():
# #     r = sr.Recognizer()
# #     with sr.Microphone() as source:
# #         audio = r.listen(source)

# #     try:
# #         text = r.recognize_google(audio)
# #         print("🗣️ Command:", text)
# #         return text.lower()
# #     except:
# #         return ""
# #     finally:
# #         del r
# #         del audio



# # # =========================
# # # ✅ YES / NO CONFIRMATION
# # # =========================
# # def listen_yes_no(timeout=4):
# #     r = sr.Recognizer()
# #     mic = sr.Microphone()
# #     try:
# #         with mic as source:
# #             audio = r.listen(source, timeout=timeout, phrase_time_limit=3)
# #         text = r.recognize_google(audio).lower()
# #         print("🗣️ Confirmation:", text)

# #         if any(x in text for x in ["yes", "yes explain"]):
# #             return True
# #         if any(x in text for x in ["no", "don't explain", "do not explain"]):
# #             return False
# #     except:
# #         pass

# #     return False


# # # =========================
# # # 🎧 BACKGROUND CONTROL LISTENER
# # # =========================
# # def control_listener():
# #     global STOP_EXPLAIN, PAUSE_EXPLAIN

# #     while not STOP_EXPLAIN:
# #         cmd = listen_command()

# #         if "stop butler" in cmd:
# #             STOP_EXPLAIN = True
# #             speak("Okay, stopping explanation.")
# #             break

# #         if "pause butler" in cmd:
# #             PAUSE_EXPLAIN = True
# #             speak("Paused.")

# #         if "resume butler" in cmd:
# #             PAUSE_EXPLAIN = False
# #             speak("Resuming.")

# #         if "don't" in cmd or "do not" in cmd:
# #             STOP_EXPLAIN = True
# #             speak("Explanation cancelled.")
# #             break


# # # =========================
# # # 🔊 SPEAK WITH CONTROL
# # # =========================
# # def speak_with_control(text):
# #     global STOP_EXPLAIN, PAUSE_EXPLAIN

# #     sentences = text.split(". ")
# #     for line in sentences:
# #         if STOP_EXPLAIN:
# #             break

# #         while PAUSE_EXPLAIN:
# #             time.sleep(0.2)

# #         speak(line)
# #         time.sleep(0.1)


# # # =========================
# # # 🔁 STATE MACHINE
# # # =========================
# # STATE = "WAITING_WAKE"

# # print("🤖 Say 'Hey Butler' to begin...")

# # while True:

# #     if STATE == "WAITING_WAKE":
# #         if listen_for_wake_word():
# #             STATE = "WAITING_COMMAND"
# #             time.sleep(0.6)

# #     elif STATE == "WAITING_COMMAND":

# #         speak("How may I help you sir")
# #         command_text = listen_command()
# #         command = detect_command(command_text)

# #         image_path = None

# #         if command == "camera":
# #             speak("Capturing image in three")
# #             time.sleep(1)
# #             speak("Two")
# #             time.sleep(1)
# #             speak("One")
# #             time.sleep(0.5)
# #             image_path = capture_mobile_camera()

# #         elif command == "browse":
# #             speak("Please select an image from your laptop.")
# #             time.sleep(1.2)
# #             image_path = browse_image()

# #         else:
# #             speak("I did not understand the command.")
# #             STATE = "WAITING_WAKE"
# #             continue

# #         if image_path:

# #             label, confidence = classify_image(image_path)
# #             category = map_category(label)

# #             print(f"🖼️ Image detected as: {category} ({label}, {confidence:.2f})")
# #             speak(f"This image belongs to {category}")

# #             raw_text = extract_text(image_path)

# #             if not looks_like_text_image(raw_text):
# #                 speak("This image does not contain readable text.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             if not is_meaningful_text(raw_text):
# #                 speak("The text is detected but not clear enough.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             clean_text = clean_ocr_text(raw_text)

# #             print("\n===== OCR CLEAN TEXT =====")
# #             print(clean_text)

# #             if not clean_text:
# #                 speak("The extracted text could not be understood.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             speak("I have extracted the text. Do you want me to explain it?")
# #             user_choice = listen_yes_no()

# #             if not user_choice:
# #                 speak("Okay, I will not explain.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             STOP_EXPLAIN = False
# #             PAUSE_EXPLAIN = False

# #             speak("Alright, explaining now.")

# #             explanation = explain_line_by_line(clean_text)

# #             # 🔥 FINAL FIX APPLIED HERE
# #             explanation = make_speech_friendly(explanation)

# #             print("\n===== SMART EXPLANATION =====")
# #             print(explanation)

# #             listener_thread = threading.Thread(
# #                 target=control_listener,
# #                 daemon=True
# #             )
# #             listener_thread.start()

# #             speak_with_control(explanation)

# #         time.sleep(0.5)
# #         STATE = "WAITING_WAKE"




# # from wake_word import listen_for_wake_word
# # from camera import capture_mobile_camera
# # from vision import extract_text
# # from tts import speak
# # from file_picker import browse_image
# # from command import detect_command
# # from llm import clean_ocr_text, explain_line_by_line
# # from image_classifier import classify_image, map_category

# # import speech_recognition as sr
# # import time
# # import threading
# # import re


# # # =========================
# # # 🧠 GLOBAL FLAGS
# # # =========================
# # STOP_EXPLAIN = False
# # PAUSE_EXPLAIN = False


# # # =========================
# # # 🗣️ SPEECH FRIENDLY OUTPUT
# # # =========================
# # def make_speech_friendly(text):
# #     if not text:
# #         return text
# #     text = re.sub(r"#+", "", text)
# #     text = re.sub(r"\n\s*\d+\.\s*", ". ", text)
# #     text = re.sub(r"\n\s*-\s*", ". ", text)
# #     text = re.sub(r"\s{2,}", " ", text)
# #     return text.strip()


# # # =========================
# # # 🧠 OCR VALIDATION
# # # =========================
# # def is_meaningful_text(text):
# #     if not text:
# #         return False
# #     text = text.strip()
# #     if len(text) < 15:
# #         return False
# #     if len(text.split()) < 4:
# #         return False
# #     letters = sum(c.isalpha() for c in text)
# #     return letters / max(len(text), 1) > 0.5


# # def looks_like_text_image(text):
# #     if not text:
# #         return False
# #     letters = sum(c.isalpha() for c in text)
# #     return len(text) > 40 and letters / max(len(text), 1) > 0.5


# # # =========================
# # # 🎤 LISTEN COMMAND
# # # =========================
# # def listen_command():
# #     r = sr.Recognizer()
# #     with sr.Microphone() as source:
# #         audio = r.listen(source)
# #     try:
# #         text = r.recognize_google(audio)
# #         print("🗣️ User:", text)
# #         return text.lower()
# #     except:
# #         return ""


# # # =========================
# # # 🔊 SPEAK WITH CONTROL
# # # =========================
# # def speak_with_control(text):
# #     global STOP_EXPLAIN, PAUSE_EXPLAIN
# #     for line in text.split(". "):
# #         if STOP_EXPLAIN:
# #             break
# #         while PAUSE_EXPLAIN:
# #             time.sleep(0.2)
# #         speak(line)
# #         time.sleep(0.1)


# # # =========================
# # # 🎧 CONTROL LISTENER
# # # =========================
# # def control_listener():
# #     global STOP_EXPLAIN, PAUSE_EXPLAIN
# #     while not STOP_EXPLAIN:
# #         cmd = listen_command()
# #         if "stop buttler" in cmd:
# #             STOP_EXPLAIN = True
# #             speak("Stopping.")
# #         elif "pause buttler" in cmd:
# #             PAUSE_EXPLAIN = True
# #             speak("Paused.")
# #         elif "resume buttler" in cmd:
# #             PAUSE_EXPLAIN = False
# #             speak("Resuming.")


# # # =========================
# # # 🤖 QUESTION-DRIVEN CHAT
# # # =========================
# # def answer_from_text(text, user_question):
# #     prompt = f"""
# # Answer the user's question using ONLY the text below.

# # Rules:
# # - Do not add extra information
# # - If answer is not present, say: "This information is not present in the image"
# # - Be simple and clear

# # TEXT:
# # {text}

# # QUESTION:
# # {user_question}
# # """
# #     return explain_line_by_line(prompt)


# # # =========================
# # # 🔁 MAIN LOOP
# # # =========================
# # STATE = "WAITING_WAKE"
# # print("🤖 Say 'Hey Butler' to begin...")

# # while True:

# #     if STATE == "WAITING_WAKE":
# #         if listen_for_wake_word():
# #             STATE = "WAITING_COMMAND"
# #             time.sleep(0.6)

# #     elif STATE == "WAITING_COMMAND":

# #         speak("How may I help you sir?")
# #         command = detect_command(listen_command())
# #         image_path = None

# #         if command == "camera":
# #             speak("Capturing image.")
# #             image_path = capture_mobile_camera()

# #         elif command == "browse":
# #             speak("Please select an image.")
# #             time.sleep(1)
# #             image_path = browse_image()

# #         else:
# #             speak("I did not understand.")
# #             STATE = "WAITING_WAKE"
# #             continue

# #         if image_path:
# #             label, confidence = classify_image(image_path)
# #             category = map_category(label)
# #             speak(f"This image belongs to {category}")

# #             raw_text = extract_text(image_path)

# #             if not looks_like_text_image(raw_text) or not is_meaningful_text(raw_text):
# #                 speak("No clear text found.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             clean_text = clean_ocr_text(raw_text)

# #             print("\n===== OCR TEXT =====")
# #             print(clean_text)

# #             speak("Text extracted. Do you want to ask any question regarding this text.")

# #             # 🔥 CHAT MODE
# #             while True:
# #                 speak("What would you like to know?")
# #                 user_question = listen_command()

# #                 if not user_question:
# #                     continue

# #                 if any(x in user_question for x in ["stop", "exit", "done", "cancel"]):
# #                     speak("Okay, exiting text mode.")
# #                     break

# #                 STOP_EXPLAIN = False
# #                 PAUSE_EXPLAIN = False

# #                 answer = answer_from_text(clean_text, user_question)
# #                 answer = make_speech_friendly(answer)

# #                 print("\n===== ANSWER =====")
# #                 print(answer)

# #                 listener_thread = threading.Thread(
# #                     target=control_listener,
# #                     daemon=True
# #                 )
# #                 listener_thread.start()

# #                 speak_with_control(answer)

# #         STATE = "WAITING_WAKE"
# #         time.sleep(0.5)


# # from wake_word import listen_for_wake_word
# # from camera import capture_mobile_camera
# # from vision import extract_text
# # from tts import speak
# # from file_picker import browse_image
# # from command import detect_command
# # from llm import clean_ocr_text, explain_line_by_line
# # from image_classifier import classify_image, map_category

# # import speech_recognition as sr
# # import time
# # import threading
# # import re


# # # =========================
# # # 🧠 GLOBAL FLAGS
# # # =========================
# # STOP_EXPLAIN = False
# # PAUSE_EXPLAIN = False


# # # =========================
# # # 🗣️ SPEECH FRIENDLY OUTPUT
# # # =========================
# # def make_speech_friendly(text):
# #     if not text:
# #         return text
# #     text = re.sub(r"#+", "", text)
# #     text = re.sub(r"\n\s*\d+\.\s*", ". ", text)
# #     text = re.sub(r"\n\s*-\s*", ". ", text)
# #     text = re.sub(r"\s{2,}", " ", text)
# #     return text.strip()


# # # =========================
# # # 🧠 OCR VALIDATION
# # # =========================
# # def is_meaningful_text(text):
# #     if not text:
# #         return False
# #     text = text.strip()
# #     if len(text) < 15:
# #         return False
# #     if len(text.split()) < 4:
# #         return False
# #     letters = sum(c.isalpha() for c in text)
# #     return letters / max(len(text), 1) > 0.5


# # def looks_like_text_image(text):
# #     if not text:
# #         return False
# #     letters = sum(c.isalpha() for c in text)
# #     return len(text) > 40 and letters / max(len(text), 1) > 0.5


# # # =========================
# # # 🎤 LISTEN COMMAND
# # # =========================
# # def listen_command():
# #     r = sr.Recognizer()
# #     with sr.Microphone() as source:
# #         audio = r.listen(source)
# #     try:
# #         text = r.recognize_google(audio)
# #         print("🗣️ User:", text)
# #         return text.lower()
# #     except:
# #         return ""


# # # =========================
# # # ✅ YES / NO CONFIRMATION
# # # =========================
# # def listen_yes_no(timeout=4):
# #     r = sr.Recognizer()
# #     with sr.Microphone() as source:
# #         try:
# #             audio = r.listen(source, timeout=timeout, phrase_time_limit=3)
# #             text = r.recognize_google(audio).lower()
# #             print("🗣️ Confirmation:", text)

# #             # ❌ negative first
# #             if any(x in text for x in [
# #                 "no",
# #                 "don't explain",
# #                 "do not explain",
# #                 "stop",
# #                 "cancel",
# #                 "no nothing"
# #             ]):
# #                 return False

# #             # ✅ positive
# #             if any(x in text for x in [
# #                 "yes",
# #                 "yes explain",
# #                 "go ahead",
# #                 "continue"
# #             ]):
# #                 return True

# #         except:
# #             pass

# #     return False


# # # =========================
# # # 🔊 SPEAK WITH CONTROL
# # # =========================
# # def speak_with_control(text):
# #     global STOP_EXPLAIN, PAUSE_EXPLAIN
# #     for line in text.split(". "):
# #         if STOP_EXPLAIN:
# #             break
# #         while PAUSE_EXPLAIN:
# #             time.sleep(0.2)
# #         speak(line)
# #         time.sleep(0.1)


# # # =========================
# # # 🎧 CONTROL LISTENER
# # # =========================
# # def control_listener():
# #     global STOP_EXPLAIN, PAUSE_EXPLAIN
# #     while not STOP_EXPLAIN:
# #         cmd = listen_command()
# #         if "stop buttler" in cmd:
# #             STOP_EXPLAIN = True
# #             speak("Stopping.")
# #         elif "pause buttler" in cmd:
# #             PAUSE_EXPLAIN = True
# #             speak("Paused.")
# #         elif "resume buttler" in cmd:
# #             PAUSE_EXPLAIN = False
# #             speak("Resuming.")


# # # =========================
# # # 🤖 QUESTION-DRIVEN CHAT
# # # =========================
# # def answer_from_text(text, user_question):
# #     prompt = f"""
# # Answer the user's question using ONLY the text below.

# # Rules:
# # - Do not add extra information
# # - If answer is not present, say: "This information is not present in the image"
# # - Be simple and clear

# # TEXT:
# # {text}

# # QUESTION:
# # {user_question}
# # """
# #     return explain_line_by_line(prompt)


# # # =========================
# # # 🔁 MAIN LOOP
# # # =========================
# # STATE = "WAITING_WAKE"
# # print("🤖 Say 'Hey Butler' to begin...")

# # while True:

# #     if STATE == "WAITING_WAKE":
# #         if listen_for_wake_word():
# #             STATE = "WAITING_COMMAND"
# #             time.sleep(0.6)

# #     elif STATE == "WAITING_COMMAND":

# #         speak("How may I help you sir?")
# #         command = detect_command(listen_command())
# #         image_path = None

# #         if command == "camera":
# #             speak("Capturing image.")
# #             image_path = capture_mobile_camera()

# #         elif command == "browse":
# #             speak("Please select an image.")
# #             time.sleep(1)
# #             image_path = browse_image()

# #         else:
# #             speak("I did not understand.")
# #             STATE = "WAITING_WAKE"
# #             continue

# #         if image_path:
# #             label, confidence = classify_image(image_path)
# #             category = map_category(label)
# #             speak(f"This image belongs to {category}")

# #             raw_text = extract_text(image_path)

# #             if not looks_like_text_image(raw_text) or not is_meaningful_text(raw_text):
# #                 speak("No clear text found.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             clean_text = clean_ocr_text(raw_text)

# #             print("\n===== OCR TEXT =====")
# #             print(clean_text)

# #             speak("Text extracted. You can now ask questions about it.")

# #             # 🔥 CHAT MODE WITH CONFIRMATION
# #             while True:
# #                 speak("What would you like to know?")
# #                 user_question = listen_command()

# #                 if not user_question:
# #                     continue

# #                 if any(x in user_question for x in ["stop", "exit", "done", "cancel"]):
# #                     speak("Okay, exiting text mode.")
# #                     break

# #                 STOP_EXPLAIN = False
# #                 PAUSE_EXPLAIN = False

# #                 answer = answer_from_text(clean_text, user_question)
# #                 answer = make_speech_friendly(answer)

# #                 print("\n===== ANSWER =====")
# #                 print(answer)

# #                 listener_thread = threading.Thread(
# #                     target=control_listener,
# #                     daemon=True
# #                 )
# #                 listener_thread.start()

# #                 speak_with_control(answer)

# #                 # ✅ CONFIRMATION GATE
# #                 speak("Do you want to know anything more?")
# #                 if not listen_yes_no():
# #                     speak("Okay, going back to wake word.")
# #                     break

# #         STATE = "WAITING_WAKE"
# #         time.sleep(0.5)




# # from wake_word import listen_for_wake_word
# # from camera import capture_mobile_camera
# # from vision import extract_text
# # from tts import speak
# # from file_picker import browse_image
# # from command import detect_command
# # from llm import clean_ocr_text, explain_line_by_line
# # from image_classifier import classify_image, map_category

# # import speech_recognition as sr
# # import time
# # import threading
# # import re


# # # =========================
# # # 🧠 GLOBAL FLAGS
# # # =========================
# # STOP_EXPLAIN = False
# # PAUSE_EXPLAIN = False
# # IN_CHAT_MODE = False   # 🔥 IMPORTANT FLAG


# # # =========================
# # # 🗣️ SPEECH FRIENDLY OUTPUT
# # # =========================
# # def make_speech_friendly(text):
# #     if not text:
# #         return text
# #     text = re.sub(r"#+", "", text)
# #     text = re.sub(r"\n\s*\d+\.\s*", ". ", text)
# #     text = re.sub(r"\n\s*-\s*", ". ", text)
# #     text = re.sub(r"\s{2,}", " ", text)
# #     return text.strip()


# # # =========================
# # # 🧠 OCR VALIDATION
# # # =========================
# # def is_meaningful_text(text):
# #     if not text:
# #         return False
# #     text = text.strip()
# #     if len(text) < 15:
# #         return False
# #     if len(text.split()) < 4:
# #         return False
# #     letters = sum(c.isalpha() for c in text)
# #     return letters / max(len(text), 1) > 0.5


# # def looks_like_text_image(text):
# #     if not text:
# #         return False
# #     letters = sum(c.isalpha() for c in text)
# #     return len(text) > 40 and letters / max(len(text), 1) > 0.5


# # # =========================
# # # 🎤 LISTEN COMMAND
# # # =========================
# # def listen_command():
# #     r = sr.Recognizer()
# #     with sr.Microphone() as source:
# #         audio = r.listen(source)
# #     try:
# #         text = r.recognize_google(audio)
# #         print("🗣️ User:", text)
# #         return text.lower()
# #     except:
# #         return ""


# # # =========================
# # # 🔊 SPEAK WITH CONTROL
# # # =========================
# # def speak_with_control(text):
# #     global STOP_EXPLAIN, PAUSE_EXPLAIN
# #     for line in text.split(". "):
# #         if STOP_EXPLAIN:
# #             break
# #         while PAUSE_EXPLAIN:
# #             time.sleep(0.2)
# #         speak(line)
# #         time.sleep(0.1)


# # # =========================
# # # 🎧 CONTROL LISTENER
# # # =========================
# # def control_listener():
# #     global STOP_EXPLAIN, PAUSE_EXPLAIN
# #     while not STOP_EXPLAIN:
# #         cmd = listen_command()

# #         if "stop butler" in cmd:
# #             STOP_EXPLAIN = True
# #             speak("Stopping.")
# #             break

# #         if "pause butler" in cmd:
# #             PAUSE_EXPLAIN = True
# #             speak("Paused.")

# #         if "resume butler" in cmd:
# #             PAUSE_EXPLAIN = False
# #             speak("Resuming.")


# # # =========================
# # # 🤖 QUESTION-DRIVEN CHAT
# # # =========================
# # def answer_from_text(text, user_question):
# #     prompt = f"""
# # Answer the user's question using ONLY the text below.

# # Rules:
# # - Do not add extra information
# # - If answer is not present, say:
# #   "This information is not present in the image"
# # - Be simple and clear

# # TEXT:
# # {text}

# # QUESTION:
# # {user_question}
# # """
# #     return explain_line_by_line(prompt)


# # # =========================
# # # 🔁 MAIN LOOP
# # # =========================
# # STATE = "WAITING_WAKE"
# # print("🤖 Say 'Hey Butler' to begin...")

# # while True:

# #     # 🔑 Wake word only when NOT in chat
# #     if STATE == "WAITING_WAKE":
# #         if not IN_CHAT_MODE and listen_for_wake_word():
# #             STATE = "WAITING_COMMAND"
# #             time.sleep(0.6)

# #     elif STATE == "WAITING_COMMAND":

# #         speak("How may I help you sir?")
# #         command = detect_command(listen_command())
# #         image_path = None

# #         if command == "camera":
# #             speak("Capturing image.")
# #             image_path = capture_mobile_camera()

# #         elif command == "browse":
# #             speak("Please select an image.")
# #             time.sleep(1)
# #             image_path = browse_image()

# #         else:
# #             speak("I did not understand.")
# #             STATE = "WAITING_WAKE"
# #             continue

# #         if image_path:
# #             label, confidence = classify_image(image_path)
# #             category = map_category(label)
# #             speak(f"This image belongs to {category}")

# #             raw_text = extract_text(image_path)

# #             if not looks_like_text_image(raw_text) or not is_meaningful_text(raw_text):
# #                 speak("No clear text found.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             clean_text = clean_ocr_text(raw_text)

# #             print("\n===== OCR TEXT =====")
# #             print(clean_text)

# #             speak("Text extracted. You can now ask questions about it.")
# #             IN_CHAT_MODE = True   # 🔥 CHAT START

# #             # =========================
# #             # 🔥 CONTINUOUS CHAT MODE
# #             # =========================
# #             while True:
# #                 speak("What would you like to know?")
# #                 user_question = listen_command()

# #                 if not user_question:
# #                     continue

# #                 # ❌ EXIT ONLY ON EXPLICIT COMMAND
# #                 if any(x in user_question for x in [
# #                     "don't explain",
# #                     "do not explain",
# #                     "stop",
# #                     "exit",
# #                     "done",
# #                     "cancel",
# #                     "no nothing"
# #                 ]):
# #                     speak("Okay, going back to wake word.")
# #                     IN_CHAT_MODE = False
# #                     break

# #                 STOP_EXPLAIN = False
# #                 PAUSE_EXPLAIN = False

# #                 answer = answer_from_text(clean_text, user_question)
# #                 answer = make_speech_friendly(answer)

# #                 print("\n===== ANSWER =====")
# #                 print(answer)

# #                 listener_thread = threading.Thread(
# #                     target=control_listener,
# #                     daemon=True
# #                 )
# #                 listener_thread.start()

# #                 speak_with_control(answer)

# #         STATE = "WAITING_WAKE"
# #         time.sleep(0.5)


# # from wake_word import listen_for_wake_word
# # from camera import capture_mobile_camera
# # from vision import extract_text
# # from tts import speak
# # from file_picker import browse_image
# # from command import detect_command
# # from llm import clean_ocr_text, explain_line_by_line
# # from image_classifier import classify_image, map_category

# # import speech_recognition as sr
# # import time
# # import re


# # # =========================
# # # 🧠 GLOBAL STATE FLAGS
# # # =========================
# # IN_CHAT_MODE = False
# # IS_SPEAKING = False   # 🔑 mic control flag


# # # =========================
# # # 🗣️ SPEECH FRIENDLY OUTPUT
# # # =========================
# # def make_speech_friendly(text):
# #     if not text:
# #         return ""
# #     text = re.sub(r"#+", "", text)
# #     text = re.sub(r"\n\s*\d+\.\s*", ". ", text)
# #     text = re.sub(r"\n\s*-\s*", ". ", text)
# #     text = re.sub(r"\s{2,}", " ", text)
# #     return text.strip()


# # # =========================
# # # 🎤 MIC LISTENER (SINGLE OWNER)
# # # =========================
# # def listen_command():
# #     global IS_SPEAKING

# #     # 🔒 mic disabled while Butler speaks
# #     while IS_SPEAKING:
# #         time.sleep(0.1)

# #     r = sr.Recognizer()
# #     with sr.Microphone() as source:
# #         audio = r.listen(source)

# #     try:
# #         text = r.recognize_google(audio)
# #         print("🗣️ User:", text)
# #         return text.lower()
# #     except:
# #         return ""


# # # =========================
# # # 🔊 SAFE SPEAK (MIC OFF)
# # # =========================
# # def speak_safe(text):
# #     global IS_SPEAKING
# #     if not text:
# #         return
# #     IS_SPEAKING = True
# #     speak(text)
# #     IS_SPEAKING = False


# # def speak_with_control(text):
# #     global IS_SPEAKING
# #     IS_SPEAKING = True
# #     for line in text.split(". "):
# #         speak(line)
# #         time.sleep(0.1)
# #     IS_SPEAKING = False


# # # =========================
# # # 🧠 OCR VALIDATION
# # # =========================
# # def is_meaningful_text(text):
# #     if not text:
# #         return False
# #     if len(text) < 20:
# #         return False
# #     letters = sum(c.isalpha() for c in text)
# #     return letters / max(len(text), 1) > 0.5


# # def looks_like_text_image(text):
# #     if not text:
# #         return False
# #     letters = sum(c.isalpha() for c in text)
# #     return len(text) > 40 and letters / max(len(text), 1) > 0.5


# # # =========================
# # # 🤖 QUESTION ANSWER FROM OCR
# # # =========================
# # def answer_from_text(text, question):
# #     prompt = f"""
# # Answer the user's question using ONLY the text below.

# # Rules:
# # - Do not add extra information
# # - If answer is not present, say:
# #   "This information is not present in the image"
# # - Be clear and simple

# # TEXT:
# # {text}

# # QUESTION:
# # {question}
# # """
# #     return explain_line_by_line(prompt)


# # # =========================
# # # 🔁 MAIN LOOP
# # # =========================
# # STATE = "WAITING_WAKE"
# # print("🤖 Say 'Hey Butler' to begin...")

# # while True:

# #     # =========================
# #     # 🔑 WAKE WORD MODE
# #     # =========================
# #     if STATE == "WAITING_WAKE":
# #         if listen_for_wake_word():
# #             STATE = "WAITING_COMMAND"
# #             time.sleep(0.5)

# #     # =========================
# #     # 🎯 COMMAND MODE
# #     # =========================
# #     elif STATE == "WAITING_COMMAND":

# #         speak_safe("How may I help you?")
# #         command = detect_command(listen_command())

# #         image_path = None

# #         if command == "camera":
# #             speak_safe("Capturing image.")
# #             image_path = capture_mobile_camera()

# #         elif command == "browse":
# #             speak_safe("Please select an image.")
# #             time.sleep(1)
# #             image_path = browse_image()

# #         else:
# #             speak_safe("I did not understand.")
# #             STATE = "WAITING_WAKE"
# #             continue

# #         # =========================
# #         # 🧠 OCR + CHAT MODE
# #         # =========================
# #         if image_path:
# #             label, conf = classify_image(image_path)
# #             category = map_category(label)
# #             speak_safe(f"This image belongs to {category}")

# #             raw_text = extract_text(image_path)

# #             if not looks_like_text_image(raw_text) or not is_meaningful_text(raw_text):
# #                 speak_safe("No clear text found.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             clean_text = clean_ocr_text(raw_text)

# #             print("\n===== OCR TEXT =====")
# #             print(clean_text)

# #             speak_safe("Text extracted.")
# #             IN_CHAT_MODE = True

# #             # =========================
# #             # 🔥 CONTINUOUS CHAT
# #             # =========================
# #             while IN_CHAT_MODE:

# #                 speak_safe("What would you like to know?")
# #                 question = listen_command()

# #                 if not question:
# #                     continue

# #                 # ❌ EXIT CHAT
# #                 if any(x in question for x in [
# #                     "no nothing",
# #                     "don't explain",
# #                     "do not explain",
# #                     "exit",
# #                     "stop",
# #                     "cancel",
# #                     "done"
# #                     "nothing"
# #                 ]):
# #                     speak_safe("No worries at all, if you think of anything i'm here just let me know..")
# #                     IN_CHAT_MODE = False
# #                     break

# #                 answer = answer_from_text(clean_text, question)
# #                 answer = make_speech_friendly(answer)

# #                 print("\n===== ANSWER =====")
# #                 print(answer)

# #                 speak_with_control(answer)

# #         STATE = "WAITING_WAKE"
# #         time.sleep(0.5)



# from wake_word import listen_for_wake_word
# from camera import capture_mobile_camera
# from vision import extract_text
# from tts import speak
# from file_picker import browse_image
# from command import detect_command
# from llm import clean_ocr_text, explain_line_by_line
# from image_classifier import classify_image, map_category
# from menu_parser import parse_menu


# import speech_recognition as sr
# import time
# import re
# import unicodedata


# # =========================
# # 🧠 GLOBAL STATE FLAGS
# # =========================
# IN_CHAT_MODE = False
# IS_SPEAKING = False   # 🔑 mic control flag


# # =========================
# # 🗣️ SPEECH FRIENDLY OUTPUT
# # =========================
# def make_speech_friendly(text):
#     if not text:
#         return ""
#     text = re.sub(r"#+", "", text)
#     text = re.sub(r"\n\s*\d+\.\s*", ". ", text)
#     text = re.sub(r"\n\s*-\s*", ". ", text)
#     text = re.sub(r"\s{2,}", " ", text)
#     return text.strip()


# # =========================
# # 🎤 MIC LISTENER (SINGLE OWNER)
# # =========================
# def listen_command():
#     global IS_SPEAKING

#     while IS_SPEAKING:
#         time.sleep(0.1)

#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         audio = r.listen(source)

#     try:
#         text = r.recognize_google(audio)
#         print("🗣️ User:", text)
#         return text.lower()
#     except:
#         return ""


# # =========================
# # 🔊 SAFE SPEAK (MIC OFF)
# # =========================
# def speak_safe(text):
#     global IS_SPEAKING
#     if not text:
#         return
#     IS_SPEAKING = True
#     speak(text)
#     IS_SPEAKING = False


# def speak_with_control(text):
#     global IS_SPEAKING
#     IS_SPEAKING = True
#     for line in text.split(". "):
#         speak(line)
#         time.sleep(0.1)
#     IS_SPEAKING = False


# # =========================
# # 🧠 MULTI-LANGUAGE OCR VALIDATION
# # =========================
# def contains_real_text(text):
#     """
#     Unicode-friendly validation:
#     Accept any script if text is long enough
#     """
#     if not text:
#         return False

#     text = text.strip()

#     # length based (language agnostic)
#     if len(text) < 25:
#         return False

#     # reject pure symbols / noise
#     meaningful_chars = [
#         c for c in text
#         if unicodedata.category(c).startswith(("L", "N"))
#     ]

#     return len(meaningful_chars) >= 20


# # =========================
# # 🤖 QUESTION ANSWER FROM OCR
# # =========================
# def answer_from_text(text, question):
#     prompt = f"""
# Answer the user's question using ONLY the text below.

# Rules:
# - Do not add extra information
# - If answer is not present, say:
#   "This information is not present in the image"
# - Be clear and simple

# TEXT:
# {text}

# QUESTION:
# {question}
# """
#     return explain_line_by_line(prompt)


# # =========================
# # 🔁 MAIN LOOP
# # =========================
# STATE = "WAITING_WAKE"
# print("🤖 Say 'Hey Butler' to begin...")

# while True:

#     # =========================
#     # 🔑 WAKE WORD MODE
#     # =========================
#     if STATE == "WAITING_WAKE":
#         if listen_for_wake_word():
#             STATE = "WAITING_COMMAND"
#             time.sleep(0.5)

#     # =========================
#     # 🎯 COMMAND MODE
#     # =========================
#     elif STATE == "WAITING_COMMAND":

#         speak_safe("How may I help you?")
#         command = detect_command(listen_command())

#         image_path = None

#         if command == "camera":
#             speak_safe("Capturing image.")
#             image_path = capture_mobile_camera()

#         elif command == "browse"or "image":
#             speak_safe("Please select an image from your device.")
#             time.sleep(1)
#             image_path = browse_image()

#         else:
#             speak_safe("I did not understand.")
#             STATE = "WAITING_WAKE"
#             continue

#         # =========================
#         # 🧠 OCR + CHAT MODE
#         # =========================
#         if image_path:
#             label, conf = classify_image(image_path)
#             category = map_category(label)
#             speak_safe(f"This image belongs to {category}")

#             raw_text = extract_text(image_path)

#             if not contains_real_text(raw_text):
#                 speak_safe("I could not find readable text in this image.")
#                 STATE = "WAITING_WAKE"
#                 continue

#             clean_text = clean_ocr_text(raw_text)

#             print("\n===== OCR TEXT =====")
#             print(clean_text)

#             speak_safe("Text extracted successfully.")
#             IN_CHAT_MODE = True

#             # =========================
#             # 🔥 CONTINUOUS CHAT
#             # =========================
#             while IN_CHAT_MODE:

#                 speak_safe("What would you like to know?")
#                 question = listen_command()

#                 if not question:
#                     continue

#                 if any(x in question for x in [
#                     "no nothing",
#                     "nothing",
#                     "don't explain",
#                     "do not explain",
#                     "exit",
#                     "stop",
#                     "cancel",
#                     "done",
#                     "no"
#                 ]):
#                     speak_safe(
#                         "No worries. If you need anything later, just say hey butler."
#                     )
#                     IN_CHAT_MODE = False
#                     break

#                 answer = answer_from_text(clean_text, question)
#                 answer = make_speech_friendly(answer)

#                 print("\n===== ANSWER =====")
#                 print(answer)

#                 speak_with_control(answer)

#         STATE = "WAITING_WAKE"
#         time.sleep(0.5)





# # from wake_word import listen_for_wake_word
# # from camera import capture_mobile_camera
# # from vision import extract_text
# # from tts import speak
# # from file_picker import browse_image
# # from command import detect_command
# # from llm import explain_line_by_line
# # from image_classifier import classify_image, map_category

# # import speech_recognition as sr
# # import time
# # import re


# # # =========================
# # # 🧠 GLOBAL FLAGS
# # # =========================
# # IN_CHAT_MODE = False
# # IS_SPEAKING = False   # mic lock


# # # =========================
# # # 🔊 SAFE SPEAK (MIC OFF)
# # # =========================
# # def speak_safe(text):
# #     global IS_SPEAKING
# #     if not text:
# #         return
# #     IS_SPEAKING = True
# #     speak(text)
# #     IS_SPEAKING = False


# # def speak_with_control(text):
# #     global IS_SPEAKING
# #     IS_SPEAKING = True
# #     for line in text.split(". "):
# #         speak(line)
# #         time.sleep(0.1)
# #     IS_SPEAKING = False


# # # =========================
# # # 🎤 SINGLE MIC OWNER
# # # =========================
# # def listen_command():
# #     global IS_SPEAKING

# #     while IS_SPEAKING:
# #         time.sleep(0.1)

# #     r = sr.Recognizer()
# #     with sr.Microphone() as source:
# #         audio = r.listen(source)

# #     try:
# #         text = r.recognize_google(audio)
# #         print("🗣️ User:", text)
# #         return text.lower()
# #     except:
# #         return ""


# # # =========================
# # # 🧠 INTENT DETECTION
# # # =========================
# # def detect_intent(text):
# #     if any(x in text for x in [
# #         "no nothing", "don't explain", "do not explain",
# #         "stop", "exit", "cancel", "done"
# #     ]):
# #         return "EXIT"

# #     if "explain" in text:
# #         return "EXPLAIN"

# #     if any(x in text for x in ["convert", "translate"]):
# #         return "TRANSLATE"

# #     if any(x in text for x in ["last line", "last paragraph", "first line"]):
# #         return "EXTRACT"

# #     return "QA"


# # # =========================
# # # 🌐 LANGUAGE DETECTION
# # # =========================
# # def detect_language(text):
# #     if "hindi" in text:
# #         return "Hindi"
# #     if "marathi" in text:
# #         return "Marathi"
# #     if "gujarati" in text:
# #         return "Gujarati"
# #     if "english" in text:
# #         return "English"
# #     return "English"


# # # =========================
# # # 🤖 LLM PROMPT BUILDER
# # # =========================
# # def build_prompt(ocr_text, user_question, intent, language):

# #     if intent == "TRANSLATE":
# #         return f"""
# # Translate the following text into {language}.
# # Do not explain.

# # TEXT:
# # {ocr_text}
# # """

# #     if intent == "EXPLAIN":
# #         return f"""
# # First translate the text into {language},
# # then explain its meaning in simple {language}.
# # Use easy words.

# # TEXT:
# # {ocr_text}
# # """

# #     if intent == "EXTRACT":
# #         return f"""
# # Answer ONLY the requested part from the text.
# # Do not add anything extra.

# # TEXT:
# # {ocr_text}

# # QUESTION:
# # {user_question}
# # """

# #     # NORMAL QA
# #     return f"""
# # Answer the user's question using ONLY the text below.
# # If the answer is not present, say:
# # "This information is not present in the image."

# # TEXT:
# # {ocr_text}

# # QUESTION:
# # {user_question}
# # """


# # # =========================
# # # 🧼 SPEECH FRIENDLY
# # # =========================
# # def make_speech_friendly(text):
# #     text = re.sub(r"\s{2,}", " ", text)
# #     return text.strip()


# # # =========================
# # # 🔁 MAIN LOOP
# # # =========================
# # STATE = "WAITING_WAKE"
# # print("🤖 Say 'Hey Butler' to begin...")

# # while True:

# #     # 🔑 WAKE WORD
# #     if STATE == "WAITING_WAKE":
# #         if listen_for_wake_word():
# #             STATE = "WAITING_COMMAND"
# #             time.sleep(0.5)

# #     # 🎯 COMMAND
# #     elif STATE == "WAITING_COMMAND":

# #         speak_safe("How may I help you?")
# #         command = detect_command(listen_command())

# #         image_path = None

# #         if command == "camera":
# #             speak_safe("Capturing image.")
# #             image_path = capture_mobile_camera()

# #         elif command == "browse":
# #             speak_safe("Please select an image.")
# #             time.sleep(1)
# #             image_path = browse_image()

# #         else:
# #             speak_safe("I did not understand.")
# #             STATE = "WAITING_WAKE"
# #             continue

# #         # =========================
# #         # 🧠 OCR + CHAT MODE
# #         # =========================
# #         if image_path:

# #             label, conf = classify_image(image_path)
# #             speak_safe(f"This image belongs to {map_category(label)}")

# #             ocr_text = extract_text(image_path)

# #             if not ocr_text or len(ocr_text.strip()) < 20:
# #                 speak_safe("No clear text found.")
# #                 STATE = "WAITING_WAKE"
# #                 continue

# #             print("\n===== OCR TEXT =====")
# #             print(ocr_text)

# #             speak_safe("Text extracted.")
# #             IN_CHAT_MODE = True

# #             while IN_CHAT_MODE:
# #                 speak_safe("What would you like to know?")
# #                 question = listen_command()
# #                 if not question:
# #                     continue

# #                 intent = detect_intent(question)

# #                 if intent == "EXIT":
# #                     speak_safe("Okay, going back to wake word.")
# #                     IN_CHAT_MODE = False
# #                     break

# #                 language = detect_language(question)
# #                 prompt = build_prompt(ocr_text, question, intent, language)

# #                 answer = explain_line_by_line(prompt)
# #                 answer = make_speech_friendly(answer)

# #                 print("\n===== ANSWER =====")
# #                 print(answer)

# #                 speak_with_control(answer)

# #         STATE = "WAITING_WAKE"
# #         time.sleep(0.5)

# from wake_word import listen_for_wake_word
# from camera import capture_mobile_camera
# from vision import extract_text
# from tts import speak
# from file_picker import browse_image
# from command import detect_command
# from llm import clean_ocr_text, explain_line_by_line
# from image_classifier import classify_image, map_category
# from menu_parser import parse_menu

# import speech_recognition as sr
# import time
# import re
# import unicodedata


# # =========================
# # 🧠 GLOBAL FLAGS
# # =========================
# IN_CHAT_MODE = False
# IS_SPEAKING = False


# # =========================
# # 🗣️ SPEECH FRIENDLY
# # =========================
# def make_speech_friendly(text):
#     if not text:
#         return ""
#     text = re.sub(r"\s{2,}", " ", text)
#     return text.strip()


# # =========================
# # 🎤 SINGLE MIC LISTENER
# # =========================
# def listen_command():
#     global IS_SPEAKING

#     while IS_SPEAKING:
#         time.sleep(0.1)

#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         audio = r.listen(source)

#     try:
#         text = r.recognize_google(audio)
#         print("🗣️ User:", text)
#         return text.lower()
#     except:
#         return ""


# # =========================
# # 🔊 SAFE SPEAK
# # =========================
# def speak_safe(text):
#     global IS_SPEAKING
#     if not text:
#         return
#     IS_SPEAKING = True
#     speak(text)
#     IS_SPEAKING = False


# def speak_with_control(text):
#     global IS_SPEAKING
#     IS_SPEAKING = True
#     for line in text.split(". "):
#         speak(line)
#         time.sleep(0.1)
#     IS_SPEAKING = False


# # =========================
# # 🧠 MULTI-LANG TEXT CHECK
# # =========================
# def contains_real_text(text):
#     if not text:
#         return False

#     text = text.strip()
#     if len(text) < 25:
#         return False

#     meaningful = [
#         c for c in text
#         if unicodedata.category(c).startswith(("L", "N"))
#     ]
#     return len(meaningful) >= 20


# # =========================
# # 🤖 LLM ANSWER
# # =========================
# def answer_from_context(context, question):
#     prompt = f"""
# Answer the user's question using ONLY the data below.

# Rules:
# - If answer not present, say: "This information is not present in the image"
# - Be simple and clear

# DATA:
# {context}

# QUESTION:
# {question}
# """
#     return explain_line_by_line(prompt)


# # =========================
# # 🔁 MAIN LOOP
# # =========================
# STATE = "WAITING_WAKE"
# print("🤖 Say 'Hey Butler' to begin...")

# while True:

#     if STATE == "WAITING_WAKE":
#         if listen_for_wake_word():
#             STATE = "WAITING_COMMAND"
#             time.sleep(0.5)

#     elif STATE == "WAITING_COMMAND":

#         speak_safe("How may I help you?")
#         command = detect_command(listen_command())

#         image_path = None

#         if command == "camera":
#             speak_safe("Capturing image.")
#             image_path = capture_mobile_camera()

#         elif command in ["browse", "image"]:
#             speak_safe("Please select an image.")
#             image_path = browse_image()

#         else:
#             speak_safe("I did not understand.")
#             STATE = "WAITING_WAKE"
#             continue

#         if image_path:
#             label, conf = classify_image(image_path)
#             category = map_category(label)
#             speak_safe(f"This image belongs to {category}")

#             raw_text = extract_text(image_path)

#             if not contains_real_text(raw_text):
#                 speak_safe("I could not find readable text.")
#                 STATE = "WAITING_WAKE"
#                 continue

#             clean_text = clean_ocr_text(raw_text)

#             print("\n===== OCR TEXT =====")
#             print(clean_text)

#             # 🔥 MENU PARSING
#             menu_data = parse_menu(clean_text)

#             if menu_data and any(menu_data.values()):
#                 context_data = menu_data
#                 speak_safe("Menu detected. You can ask about items or prices.")
#             else:
#                 context_data = clean_text
#                 speak_safe("Text extracted. You can ask questions.")

#             IN_CHAT_MODE = True

#             while IN_CHAT_MODE:
#                 speak_safe("What would you like to know?")
#                 question = listen_command()

#                 if not question:
#                     continue

#                 if any(x in question for x in [
#                     "no nothing", "nothing", "stop", "exit", "done", "cancel"
#                 ]):
#                     speak_safe("Okay. Say hey butler whenever you need me.")
#                     IN_CHAT_MODE = False
#                     break

#                 answer = answer_from_context(context_data, question)
#                 answer = make_speech_friendly(answer)

#                 print("\n===== ANSWER =====")
#                 print(answer)

#                 speak_with_control(answer)

#         STATE = "WAITING_WAKE"
#         time.sleep(0.5)






from wake_word import listen_for_wake_word
from camera import capture_mobile_camera
from vision import extract_text
from tts import speak
from file_picker import browse_image
from command import detect_command
from llm import clean_ocr_text, explain_line_by_line
from image_classifier import classify_image, map_category
from menu_parser import parse_menu

import speech_recognition as sr
import time
import re
import unicodedata


# =========================
# 🧠 GLOBAL FLAGS
# =========================
IN_CHAT_MODE = False
IS_SPEAKING = False


# =========================
# 🗣️ SPEECH FRIENDLY
# =========================
def make_speech_friendly(text):
    if not text:
        return ""
    text = re.sub(r"\s{2,}", " ", text)
    return text.strip()


# =========================
# 🎤 SINGLE MIC LISTENER
# =========================
def listen_command():
    global IS_SPEAKING

    while IS_SPEAKING:
        time.sleep(0.1)

    r = sr.Recognizer()
    with sr.Microphone() as source:
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        print("🗣️ User:", text)
        return text.lower()
    except:
        return ""


# =========================
# 🔊 SAFE SPEAK (MIC OFF)
# =========================
def speak_safe(text):
    global IS_SPEAKING
    if not text:
        return
    IS_SPEAKING = True
    speak(text)
    IS_SPEAKING = False


def speak_with_control(text):
    global IS_SPEAKING
    IS_SPEAKING = True
    for line in text.split(". "):
        speak(line)
        time.sleep(0.1)
    IS_SPEAKING = False


# =========================
# 🧠 MULTI-LANGUAGE TEXT CHECK
# =========================
def contains_real_text(text):
    if not text:
        return False

    text = text.strip()
    if len(text) < 25:
        return False

    meaningful = [
        c for c in text
        if unicodedata.category(c).startswith(("L", "N"))
    ]
    return len(meaningful) >= 20


# =========================
# 🤖 LLM ANSWER (NORMAL TEXT)
# =========================
def answer_from_context(context, question):
    prompt = f"""
Answer the user's question using ONLY the data below.

Rules:
- If answer not present, say: "This information is not present in the image"
- Be simple and clear

DATA:
{context}

QUESTION:
{question}
"""
    return explain_line_by_line(prompt)


# =========================
# 🍽️ MENU ANSWER (NO LLM)
# =========================
def answer_from_menu(menu, question):
    question = question.lower()

    for item, price in menu.items():
        if item in question:
            return f"The price of {item} is {price}."

    return "That item is not present in the menu."


# =========================
# 🔁 MAIN LOOP
# =========================
STATE = "WAITING_WAKE"
print("🤖 Say 'Hey Butler' to begin...")

while True:

    # =========================
    # 🔑 WAKE WORD
    # =========================
    if STATE == "WAITING_WAKE":
        if listen_for_wake_word():
            STATE = "WAITING_COMMAND"
            time.sleep(0.5)

    # =========================
    # 🎯 COMMAND MODE
    # =========================
    elif STATE == "WAITING_COMMAND":

        speak_safe("How may I help you?")
        command = detect_command(listen_command())

        image_path = None

        if command == "camera":
            speak_safe("Capturing image.")
            image_path = capture_mobile_camera()

        elif command in ["browse", "image"]:
            speak_safe("Please select an image.")
            image_path = browse_image()

        else:
            speak_safe("I did not understand.")
            STATE = "WAITING_WAKE"
            continue

        # =========================
        # 🧠 OCR + PARSING
        # =========================
        if image_path:
            label, conf = classify_image(image_path)
            category = map_category(label)
            speak_safe(f"This image belongs to {category}")

            raw_text = extract_text(image_path)

            if not contains_real_text(raw_text):
                speak_safe("I could not find readable text.")
                STATE = "WAITING_WAKE"
                continue

            clean_text = clean_ocr_text(raw_text)

            print("\n===== OCR TEXT =====")
            print(clean_text)

            # 🔥 MENU PARSER
            menu_data = parse_menu(clean_text)

            if menu_data and any(menu_data.values()):
                context_data = menu_data
                speak_safe("Menu detected. You can ask about items or prices.")
            else:
                context_data = clean_text
                speak_safe("Text extracted. You can ask questions.")

            IN_CHAT_MODE = True

            # =========================
            # 🔥 CHAT MODE
            # =========================
            while IN_CHAT_MODE:
                speak_safe("What would you like to know?")
                question = listen_command()

                if not question:
                    continue

                if any(x in question for x in [
                    "no nothing", "nothing", "stop", "exit", "done", "cancel"
                ]):
                    speak_safe("Okay. Say hey butler whenever you need me.")
                    IN_CHAT_MODE = False
                    break

                # ✅ DECISION
                if isinstance(context_data, dict):
                    answer = answer_from_menu(context_data, question)
                else:
                    answer = answer_from_context(context_data, question)

                answer = make_speech_friendly(answer)

                print("\n===== ANSWER =====")
                print(answer)

                speak_with_control(answer)

        STATE = "WAITING_WAKE"
        time.sleep(0.5)

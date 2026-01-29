# import os
# import re
# import requests
# from dotenv import load_dotenv
# import urllib3
# urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


# # ===============================
# # 🔑 Load API Key
# # ===============================
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# ENV_PATH = os.path.join(BASE_DIR, ".env")
# load_dotenv(dotenv_path=ENV_PATH)

# PERPLEXITY_API_KEY = os.getenv("PERPLEXITY_API_KEY")


# # ===============================
# # ✨ CLEAN OCR TEXT
# # ===============================
# def clean_ocr_text(ocr_text):
#     if not ocr_text or not ocr_text.strip():
#         return ""

#     if not PERPLEXITY_API_KEY:
#         return ""

#     prompt = f"""
# You are given raw OCR text.

# STRICT RULES:
# - Remove symbols like *, •, -, |, =, _
# - Remove references like [1], [2][3], (ref), (source)
# - Remove decorative or repeated lines
# - Keep only meaningful human-readable sentences
# - Do NOT explain anything
# - Do NOT add extra text
# - Return ONLY clean readable text

# OCR Text:
# {ocr_text}
# """

#     return _call_llm(prompt, temperature=0.1)


# # ===============================
# # 🧠 SMART EXPLANATION
# # ===============================
# def explain_line_by_line(clean_text, mode="normal", language="english"):
#     if not clean_text or not clean_text.strip():
#         return "I could not understand the text."

#     if not PERPLEXITY_API_KEY:
#         return "Perplexity API key is not set."

#     # 🔤 Language instruction
#     if language == "hindi":
#         lang_instruction = "Explain everything in simple Hindi."
#     elif language == "hinglish":
#         lang_instruction = "Explain in Hinglish, mixing Hindi and English naturally."
#     else:
#         lang_instruction = "Explain in simple English."

#     # 📏 Mode instruction
#     if mode == "brief":
#         mode_instruction = "Keep the explanation very short."
#     elif mode == "detailed":
#         mode_instruction = "Explain in detail."
#     elif mode == "summary":
#         mode_instruction = "Give a short summary."
#     else:
#         mode_instruction = "Explain the important points clearly."

#     prompt = f"""
# You are a smart voice assistant.

# Rules:
# - Ignore symbols, bullets, stars, references
# - Do not read brackets or citations
# - Speak only meaningful information
# - Sound natural and human

# {lang_instruction}
# {mode_instruction}

# Text:
# {clean_text}
# """

#     explanation = _call_llm(prompt, temperature=0.3)
#     return _post_process(explanation)


# # ===============================
# # 🔥 INTERNAL LLM CALL
# # ===============================
# def _call_llm(prompt, temperature=0.2):
#     url = "https://api.perplexity.ai/chat/completions"

#     headers = {
#         "Authorization": f"Bearer {PERPLEXITY_API_KEY}",
#         "Content-Type": "application/json"
#     }

#     payload = {
#         "model": "sonar",
#         "messages": [
#             {"role": "user", "content": prompt}
#         ],
#         "temperature": temperature
#     }

#     response = requests.post(url, json=payload, headers=headers, timeout=30,verify=False)

#     if response.status_code != 200:
#         print("❌ Perplexity API error:", response.status_code, response.text)
#         return "I could not understand the text."

#     return response.json()["choices"][0]["message"]["content"].strip()


# # ===============================
# # 🧹 FINAL CLEANER
# # ===============================
# def _post_process(text):
#     if not text:
#         return text

#     text = re.sub(r"\[[^\]]*\]", "", text)
#     text = re.sub(r"\([^)]*\)", "", text)
#     text = re.sub(r"[*•\-_=|]+", " ", text)
#     text = re.sub(r"\s+", " ", text)

#     return text.strip()


import os
import re
import requests
from dotenv import load_dotenv
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ===============================
# 🔑 Load API Key
# ===============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_PATH = os.path.join(BASE_DIR, ".env")
load_dotenv(dotenv_path=ENV_PATH)

PERPLEXITY_API_KEY = os.getenv("PERPLEXITY_API_KEY")


# ===============================
# 🧼 OCR TEXT CLEANER (OPTIONAL)
# NOTE: This does NOT replace OCR.
# It only removes obvious noise.
# ===============================
def clean_ocr_text(ocr_text):
    if not ocr_text or not ocr_text.strip():
        return ocr_text

    # ❌ Never let LLM replace OCR if key missing
    if not PERPLEXITY_API_KEY:
        return ocr_text

    prompt = f"""
You are a text cleaner.

Rules:
- DO NOT explain
- DO NOT add anything new
- DO NOT use markdown
- DO NOT use headings or bullets
- Just remove obvious OCR noise and keep text readable

OCR TEXT:
{ocr_text}

Return ONLY the cleaned text.
"""

    try:
        return _call_llm(prompt, temperature=0.1)
    except:
        return ocr_text


# ===============================
# 🧠 SMART SPOKEN EXPLANATION
# ===============================
def explain_line_by_line(clean_text, mode="normal", language="english"):
    if not clean_text or not clean_text.strip():
        return "I could not understand the text."

    if not PERPLEXITY_API_KEY:
        return "Explanation service is unavailable."

    # 🔤 Language
    if language == "hindi":
        lang_instruction = "Explain in simple spoken Hindi."
    elif language == "hinglish":
        lang_instruction = "Explain in natural Hinglish."
    else:
        lang_instruction = "Explain in simple spoken English."

    # 📏 Mode
    if mode == "brief":
        mode_instruction = "Keep it very short."
    elif mode == "detailed":
        mode_instruction = "Explain in detail, but conversational."
    elif mode == "summary":
        mode_instruction = "Give a short spoken summary."
    else:
        mode_instruction = "Explain clearly as if speaking to a person."

    prompt = f"""
You are a VOICE assistant.

IMPORTANT RULES:
- DO NOT use headings
- DO NOT use markdown (##, **, -, numbers)
- DO NOT say "step one" or "how it works"
- DO NOT read code formatting
- Speak naturally like a human
- Use short clear sentences

{lang_instruction}
{mode_instruction}

TEXT:
{clean_text}

Now explain this in a SMART, HUMAN, SPOKEN way.
"""

    try:
        explanation = _call_llm(prompt, temperature=0.35)
        return _post_process(explanation)
    except:
        return "I have extracted the text, but cannot explain it right now."


# ===============================
# 🔥 INTERNAL LLM CALL
# ===============================
def _call_llm(prompt, temperature=0.3):
    url = "https://api.perplexity.ai/chat/completions"

    headers = {
        "Authorization": f"Bearer {PERPLEXITY_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "sonar-pro",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": temperature
    }

    response = requests.post(
        url,
        json=payload,
        headers=headers,
        timeout=30,
        verify=False
    )

    if response.status_code != 200:
        print("❌ Perplexity API error:", response.status_code)
        return ""

    return response.json()["choices"][0]["message"]["content"].strip()


# ===============================
# 🧹 FINAL SPEECH CLEANER
# ===============================
def _post_process(text):
    if not text:
        return text

    # remove markdown / symbols
    text = re.sub(r"#+", "", text)
    text = re.sub(r"\[[^\]]*\]", "", text)
    text = re.sub(r"\([^)]*\)", "", text)
    text = re.sub(r"[*•_=|]+", " ", text)

    # remove numbered / bullet patterns
    text = re.sub(r"\b\d+\.\s*", "", text)
    text = re.sub(r"\s{2,}", " ", text)

    return text.strip()

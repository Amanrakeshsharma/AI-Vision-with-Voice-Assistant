# import pytesseract
# import cv2

# # Tell python where tesseract.exe is
# pytesseract.pytesseract.tesseract_cmd = (
#     r"C:\Program Files\Tesseract-OCR\tesseract.exe"
# )

# def extract_text(image_path):
#     img = cv2.imread(image_path)
#     gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

#     text = pytesseract.image_to_string(gray)
#     return text.strip()

# import pytesseract
# import cv2
# import os

# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


# # =========================
# # 🌍 ENABLE 10 LANGUAGES
# # =========================
# OCR_LANGS = "eng+hin+mar+guj+ben+tam+tel+kan+mal+ara"


# # =========================
# # 🔍 IMAGE → TEXT (OCR)
# # =========================
# def extract_text(image_path):
#     if not image_path or not os.path.exists(image_path):
#         return ""

#     try:
#         # 📷 Read image
#         img = cv2.imread(image_path)

#         if img is None:
#             return ""

#         # 🧼 Preprocessing (important for Indian languages)
#         gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#         gray = cv2.threshold(
#             gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU
#         )[1]

#         # 🧠 OCR config
#         custom_config = r"--oem 3 --psm 6"

#         # 🔥 MULTI-LANGUAGE OCR
#         text = pytesseract.image_to_string(
#             gray,
#             lang=OCR_LANGS,
#             config=custom_config
#         )

#         return text.strip()

#     except Exception as e:
#         print("OCR Error:", e)
#         return ""

import pytesseract
import cv2
import os
import numpy as np

# 🔧 Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# =========================
# 🌍 ENABLE MULTI-LANGUAGE OCR (10 LANGUAGES)
# =========================
OCR_LANGS = "eng+hin+mar+guj+ben+tam+tel+kan+mal+ara"


# =========================
# 🔍 IMAGE → TEXT (MULTI-LANGUAGE OCR)
# =========================
def extract_text(image_path):
    if not image_path or not os.path.exists(image_path):
        return ""

    try:
        # 📷 Load image
        img = cv2.imread(image_path)

        if img is None:
            return ""

        # 🧼 Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # 🧠 Improve contrast (VERY IMPORTANT for Indian scripts)
        gray = cv2.normalize(
            gray, None, alpha=0, beta=255, norm_type=cv2.NORM_MINMAX
        )

        # 🧼 Mild noise removal (do NOT destroy strokes)
        gray = cv2.GaussianBlur(gray, (3, 3), 0)

        # 🧠 OCR config (more flexible)
        custom_config = r"--oem 3 --psm 3"

        # 🔥 First OCR pass (no threshold)
        text1 = pytesseract.image_to_string(
            gray,
            lang=OCR_LANGS,
            config=custom_config
        )

        # 🔥 Second OCR pass (adaptive threshold – safer than OTSU)
        thresh = cv2.adaptiveThreshold(
            gray,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            31,
            2
        )

        text2 = pytesseract.image_to_string(
            thresh,
            lang=OCR_LANGS,
            config=custom_config
        )

        # 🧠 Pick better result
        final_text = text1 if len(text1.strip()) >= len(text2.strip()) else text2

        return final_text.strip()

    except Exception as e:
        print("OCR Error:", e)
        return ""

# import re

# # =========================
# # 🧠 MAIN MENU PARSER
# # =========================
# def parse_menu(ocr_text: str):
#     """
#     Takes raw OCR text and returns structured menu dict
#     """

#     if not ocr_text:
#         return {}

#     lines = [l.strip() for l in ocr_text.splitlines() if l.strip()]

#     menu = {}
#     current_section = "others"
#     menu[current_section] = []

#     for line in lines:

#         clean = clean_line(line)
#         if not clean:
#             continue

#         # 🔹 SECTION DETECTION
#         section = detect_section(clean)
#         if section:
#             current_section = section
#             if current_section not in menu:
#                 menu[current_section] = []
#             continue

#         # 🔹 ITEM + PRICE DETECTION
#         item = extract_item_price(clean)
#         if item:
#             menu[current_section].append(item)

#     # ❌ empty sections remove
#     menu = {k: v for k, v in menu.items() if v}

#     return menu


# # =========================
# # 🧼 CLEAN OCR LINE
# # =========================
# def clean_line(line: str):
#     """
#     Remove garbage OCR lines
#     """

#     # remove weird characters
#     line = re.sub(r"[^\w\s₹.]", "", line)
#     line = re.sub(r"\s{2,}", " ", line).strip()

#     # ❌ ignore numeric-only lines
#     if re.fullmatch(r"\d+", line):
#         return None

#     # ❌ too short
#     if len(line) < 4:
#         return None

#     # ❌ not enough letters
#     letters = sum(c.isalpha() for c in line)
#     if letters < 3:
#         return None

#     return line


# # =========================
# # 📌 SECTION DETECTION
# # =========================
# def detect_section(line: str):
#     l = line.lower()

#     section_map = {
#         "veg": ["veg", "vegetarian", "pure veg"],
#         "non_veg": ["non veg", "nonveg", "chicken", "mutton"],
#         "starters": ["starter", "starter", "appetizer"],
#         "rolls": ["roll"],
#         "rice": ["rice", "biryani", "pulao"],
#         "drinks": ["drink", "beverage", "cold", "juice"],
#     }

#     for section, keywords in section_map.items():
#         for k in keywords:
#             if l == k or l.startswith(k):
#                 return section

#     return None


# # =========================
# # 🍽️ ITEM + PRICE DETECTOR
# # =========================
# def extract_item_price(line: str):
#     """
#     Extract item name and price
#     """

#     # price at end (most common)
#     match = re.search(r"(.*?)(\d{2,4})$", line)
#     if match:
#         name = match.group(1).strip()
#         price = match.group(2)

#         # sanity checks
#         if len(name) < 3:
#             return None

#         return {
#             "name": title_case(name),
#             "price": int(price)
#         }

#     return None


# # =========================
# # ✨ TITLE CASE
# # =========================
# def title_case(text: str):
#     return " ".join(w.capitalize() for w in text.split())



# # import re

# # def parse_menu(text):
# #     """
# #     Converts raw OCR menu text into structured menu:
# #     {
# #         "veg": [(item, price)],
# #         "non_veg": [(item, price)],
# #         "others": [(item, price)]
# #     }
# #     """

# #     if not text:
# #         return {}

# #     menu = {
# #         "veg": [],
# #         "non_veg": [],
# #         "others": []
# #     }

# #     lines = text.splitlines()

# #     for line in lines:
# #         line = line.strip()
# #         if not line:
# #             continue

# #         # item + price pattern
# #         match = re.search(r"([A-Za-z\s]+)\s+(\d+)", line)
# #         if not match:
# #             continue

# #         item = match.group(1).strip()
# #         price = match.group(2)

# #         item_lower = item.lower()

# #         if any(x in item_lower for x in ["paneer", "veg", "mushroom", "chap", "peas"]):
# #             menu["veg"].append((item, price))

# #         elif any(x in item_lower for x in ["chicken", "mutton", "egg", "fish"]):
# #             menu["non_veg"].append((item, price))

# #         else:
# #             menu["others"].append((item, price))

# #     return menu


import re

# -------------------------
# Helper: normalize text
# -------------------------
def normalize_item(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)
    text = re.sub(r"\s{2,}", " ", text)
    return text.strip()


# -------------------------
# MAIN MENU PARSER
# -------------------------
def parse_menu(ocr_text):
    if not ocr_text:
        return {}

    lines = [l.strip() for l in ocr_text.splitlines() if l.strip()]
    menu = {}

    last_item = None

    for line in lines:

        # fix common OCR issues
        line = line.replace("O", "0")  # O → 0
        line = line.replace("$", "")

        # case 1: "ITEM NAME 120"
        match = re.search(r"([A-Za-z\s]+)\s+(\d{2,4})$", line)
        if match:
            item = normalize_item(match.group(1))
            price = int(match.group(2))

            menu[item] = price
            last_item = None
            continue

        # case 2: only item name
        if re.search(r"[A-Za-z]", line) and not re.search(r"\d", line):
            last_item = normalize_item(line)
            continue

        # case 3: only price (attach to previous item)
        if last_item and re.fullmatch(r"\d{2,4}", line):
            menu[last_item] = int(line)
            last_item = None
            continue

    return menu

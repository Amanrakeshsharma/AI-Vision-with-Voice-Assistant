def detect_command(text):
    if not text:
        return None

    text = text.lower().strip()

    # 📷 CAMERA INTENT
    if any(word in text for word in [
        "camera", "photo", "capture", "click"
    ]):
        return "camera"

    # 🖼️ BROWSE / GALLERY INTENT
    if any(word in text for word in [
        "browse", "browser", "image", "images",
        "gallery", "file", "files", "house"
    ]):
        return "browse"

    return None

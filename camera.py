import cv2
import time

# 🔹 CHANGE THIS IP IF NEEDED
MOBILE_CAMERA_URL = "http://192.168.1.16:8080/video"


def capture_mobile_camera():
    print("📷 Connecting to mobile camera...")

    cap = cv2.VideoCapture(MOBILE_CAMERA_URL)

    if not cap.isOpened():
        print("❌ Mobile camera stream open nahi ho paaya")
        return None

    # camera warm-up
    time.sleep(2)

    ret, frame = cap.read()

    if not ret:
        print("❌ Mobile camera se frame nahi mila")
        cap.release()
        return None

    image_path = "mobile_capture.jpg"
    cv2.imwrite(image_path, frame)

    cap.release()

    print("✅ Mobile image captured:", image_path)
    return image_path

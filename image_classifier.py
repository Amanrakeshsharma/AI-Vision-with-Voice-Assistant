from tensorflow.keras.applications.mobilenet_v2 import (
    MobileNetV2, preprocess_input, decode_predictions
)
from tensorflow.keras.preprocessing import image
import numpy as np

model = MobileNetV2(weights="imagenet")

def classify_image(img_path):
    img = image.load_img(img_path, target_size=(224, 224))
    arr = image.img_to_array(img)
    arr = np.expand_dims(arr, axis=0)
    arr = preprocess_input(arr)

    preds = model.predict(arr)
    label = decode_predictions(preds, top=1)[0][0]

    return label[1], float(label[2])


def map_category(label):
    if label in ["laptop", "desktop_computer", "monitor", "screen"]:
        return "code or screen image"

    if label in ["book", "notebook", "menu", "paper"]:
        return "document image"

    if label in ["person", "man", "woman", "face"]:
        return "human image"

    if label in ["dog", "cat", "animal"]:
        return "animal image"

    return "general object image"

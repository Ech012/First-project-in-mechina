from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import mediapipe as mp
from io import BytesIO
import requests
from internet_methods import headers
from constants import IMG_LINK
from PIL import Image
import numpy as np

from constants import SUSPICIOUS_KEYWORDS
def load_model():

    base_options = python.BaseOptions(model_asset_path='efficientnet_lite2.tflite')
    options = vision.ImageClassifierOptions(
        base_options=base_options, max_results=4)
    classifier = vision.ImageClassifier.create_from_options(options)
    return classifier


def check_img(url, classifier):
    #converting the image in to bytes
    img = requests.get(url, headers=headers)
    img_bytes = BytesIO(img.content)
    #set the begging of the bytys image
    img_bytes.seek(0)
    #open the image using the pil model
    pil_image = Image.open(img_bytes).convert("RGB")
    #convert the imaage in to an array to pass it to the Image object
    numpy_image = np.array(pil_image)
    #creating the image object
    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=numpy_image
    )

    classification_result = classifier.classify(mp_image)
    top_category = classification_result.classifications[0].categories[0]
    category_name = top_category.category_name
    category_score = top_category.score
    if category_name in SUSPICIOUS_KEYWORDS:
        senten = f"""{category_name} : {category_score}
                    this image is suspicicous"""
        return senten
    else:
        senten = f"""{category_name} : {category_score}
                    this image is not suspicicous"""
        return senten


def main_model_function(url):
    c = load_model()
    return check_img(url, c)



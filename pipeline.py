import cv2
import os
import numpy as np

# Directory containing original images
IMAGE_DIR = "images"

# Standard image size used across the pipeline
TARGET_SIZE = (256, 256)


def preprocess(image_path):
    """
    Loads and preprocesses an image:
    - converts to grayscale
    - resizes to standard dimensions
    """
    image = cv2.imread(image_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, TARGET_SIZE)
    return resized


def rule_based_decision(image):
    """
    Applies simple rule-based logic to classify image quality.
    This simulates a preliminary screening step in AI pipelines.
    """
    blur_score = cv2.Laplacian(image, cv2.CV_64F).var()
    brightness = np.mean(image)

    if blur_score < 80:
        return "Needs Review (Blurry)"

    if brightness < 50:
        return "Needs Review (Dark)"

    if brightness > 200:
        return "High Risk (Overexposed)"

    return "Normal"


# End-to-end pipeline execution
for image_name in sorted(os.listdir(IMAGE_DIR)):
    image_path = os.path.join(IMAGE_DIR, image_name)

    processed_image = preprocess(image_path)
    decision = rule_based_decision(processed_image)

    print(f"{image_name} → {decision}")

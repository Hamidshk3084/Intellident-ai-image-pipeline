import cv2
import os
import numpy as np

# Directory containing preprocessed images
IMAGE_DIR = "processed_images"

# Thresholds for quality checks
BLUR_THRESHOLD = 80
LOW_BRIGHTNESS = 50
HIGH_BRIGHTNESS = 200


def check_image_quality(image):
    """
    Evaluates image quality based on blur and brightness.

    Returns:
        status (str): quality assessment label
    """
    # Variance of Laplacian is a common blur detection metric
    blur_score = cv2.Laplacian(image, cv2.CV_64F).var()

    # Mean pixel value represents overall brightness
    brightness = np.mean(image)

    if blur_score < BLUR_THRESHOLD:
        return "Poor (Blurry)"

    if brightness < LOW_BRIGHTNESS:
        return "Poor (Too Dark)"

    if brightness > HIGH_BRIGHTNESS:
        return "Poor (Too Bright)"

    return "Good"


# Evaluate quality for each image
for image_name in sorted(os.listdir(IMAGE_DIR)):
    image_path = os.path.join(IMAGE_DIR, image_name)

    # Load image in grayscale mode
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

    status = check_image_quality(image)

    print(f"{image_name} → {status}")

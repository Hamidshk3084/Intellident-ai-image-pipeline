import cv2
import os
import numpy as np

# Directory containing original images
IMAGE_DIR = "images"

# Directory to save processed (grayscale + resized) images
OUTPUT_DIR = "processed_images"

# Target size for all images (standardization step)
TARGET_SIZE = (256, 256)

# Create output directory if it does not exist
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_and_process(image_path):
    """
    Loads an image, converts it to grayscale, resizes it,
    and calculates basic statistics.

    Returns:
        processed_image (ndarray): grayscale, resized image
        resolution (tuple): (width, height)
        mean_intensity (float): average pixel intensity
    """
    image = cv2.imread(image_path)

    # Safety check: ensures image is loaded correctly
    if image is None:
        raise ValueError(f"Failed to load image: {image_path}")

    # Convert image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Resize image to a fixed size for consistency
    resized = cv2.resize(gray, TARGET_SIZE)

    # Extract resolution and mean pixel intensity
    height, width = resized.shape
    mean_intensity = np.mean(resized)

    return resized, (width, height), mean_intensity


# Process each image in a deterministic order
for image_name in sorted(os.listdir(IMAGE_DIR)):
    image_path = os.path.join(IMAGE_DIR, image_name)

    processed_image, resolution, mean_intensity = load_and_process(image_path)

    # Save processed image
    output_path = os.path.join(OUTPUT_DIR, image_name)
    cv2.imwrite(output_path, processed_image)

    # Print statistics for each image
    print(f"Image: {image_name}")
    print(f"Resolution: {resolution}")
    print(f"Mean Intensity: {mean_intensity:.2f}")
    print("-" * 40)

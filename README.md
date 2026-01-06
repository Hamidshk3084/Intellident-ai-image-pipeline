# IntelliDent AI – Technical Task Submission

## 1. Introduction

This project demonstrates a simple image-processing and analysis workflow inspired by real-world AI pipelines used in medical and imaging domains.

The goal of this submission is **not** to build a diagnostic AI system, but to show:
- correct handling of image data
- basic preprocessing techniques
- quality control logic
- clear, explainable decision-making
- clean and readable Python code

All decisions in this project are intentionally simple and transparent.


## 2. What This Project Does (High-Level)

The project performs the following steps:

1. Loads a set of images from disk  
2. Converts them into a consistent format  
3. Extracts basic numerical information from each image  
4. Checks image quality (dark, bright, blurry)  
5. Produces a final rule-based decision for each image  

Each step reflects how real AI pipelines are built **before** machine learning models are introduced.


## 3. Dataset Explanation

### Image Selection
- The dataset contains **15 non-medical images**
- Images were intentionally chosen to vary in:
  - brightness (bright, dark)
  - sharpness (clear, slightly blurry)
  - noise and lighting conditions

### Why Non-Medical Images Were Used
- The task focuses on **image processing logic**, not medical interpretation
- Using non-medical images avoids privacy and ethical concerns
- Pixel-level operations behave the same regardless of image content

### Important Note
Images are **not** used to infer meaning, objects, or diagnoses.  
They are treated purely as numerical data (pixel values).


## 4. Task 1: Image Loader & Analyzer

### Purpose
Before any AI or analysis can happen, images must be:
- loaded correctly
- standardized
- inspected numerically

This task simulates that preprocessing stage.

### What Was Done
For each image:
- Loaded from disk using OpenCV
- Converted to grayscale  
- Resized to **256 × 256** pixels for consistency
- Computed:
  - image resolution
  - mean pixel intensity

### Why Grayscale?
- Reduces complexity
- Many medical imaging systems operate in grayscale
- Simplifies statistical analysis

### Why Mean Pixel Intensity?
- Indicates overall brightness of the image
- Helps detect underexposed or overexposed images

### Output
Printed statistics such as:
Image: image6.jpg
Resolution: (256, 256)
Mean Intensity: 38.04


## 5. Task 3: Image Quality Checker

### Purpose
Poor-quality images can degrade AI systems.  
This step simulates **dataset quality control**.

### Quality Checks Implemented

#### 1. Blur Detection
- Uses **variance of Laplacian**
- Measures the presence of sharp edges
- Lower variance → fewer edges → potential blur

#### 2. Brightness Checks
- Mean pixel intensity used to detect:
  - images that are too dark
  - images that are too bright

### Thresholds Used
- Blur threshold: heuristic starting value
- Brightness thresholds chosen based on observed image statistics

### Output Labels
Each image is classified as:
- Good
- Poor (Too Dark)
- Poor (Too Bright)
- Poor (Blurry)

Example:
image10.jpg → Poor (Too Dark)


## 6. Explanation: What Is Laplacian Blur Detection?

The Laplacian operator highlights **rapid intensity changes** (edges).

- Sharp images contain many strong edges
- Blurry images smooth out edges

By computing the **variance** of the Laplacian response:
- High variance → sharp image
- Low variance → blurry image

This is a common, fast, and explainable blur-detection technique.

Important note:
- Visual blur does not always equal numerical blur
- Thresholds are dataset-dependent


## 7. Task 10: Mini AI Pipeline Integration

### Purpose
This task combines all steps into a single, logical pipeline.

### Pipeline Stages
1. Load image
2. Convert to grayscale
3. Resize image
4. Perform quality analysis
5. Apply rule-based decision logic

### Rule-Based Decisions
Based on blur score and brightness, each image is labeled as:
- Normal
- Needs Review (Dark)
- Needs Review (Blurry)
- High Risk (Overexposed)

### Why Rule-Based?
- Fully explainable
- Easy to audit
- Common in early-stage medical AI systems
- Avoids black-box behavior

### Example Output
image6.jpg → Needs Review (Dark)
image1.jpg → Normal



## 8. Observations From Results

- Low brightness was the most common quality issue in the dataset
- Blur detection logic was present but triggered less frequently
- This behavior reflects real-world data variability

The results are consistent, deterministic, and interpretable.


## 9. Project Structure

intellident_ai_tasks/
│
├── images/ # Original input images
├── processed_images/ # Grayscale and resized images
│
├── image_loader.py # Task 1: preprocessing & statistics
├── quality_checker.py # Task 3: quality control
├── pipeline.py # Task 10: integrated pipeline
│
└── README.md


## 10. Tools and Libraries Used

- Python
- OpenCV (image processing)
- NumPy (numerical operations)

No machine learning models were used, as the focus was on fundamentals and explainability.


## 11. How to Run the Project

Run scripts in order:

python image_loader.py
python quality_checker.py
python pipeline.py


## 12. Resources and Acknowledgements

Image resources were sourced from Pixabay, a public platform providing royalty-free images.
ChatGPT was used as an assistance tool for:
understanding task requirements
structuring the solution
improving code clarity and documentation
All code logic, parameter choices, and explanations were reviewed and implemented with understanding of the underlying concepts.
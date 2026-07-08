# Image Toxicity Analyzer using Gemini API

An AI-powered image moderation system built with Python and the Gemini Vision API that analyzes uploaded images and classifies them as **Toxic** or **Non-Toxic**.

## Features

* Analyze images using Gemini Vision API
* Binary classification:

  * Toxic
  * Non-Toxic
* Detects potentially harmful content such as:

  * Explicit adult content
  * Nudity
  * Violence
  * Gore
  * Hate symbols
  * Harassment
  * Offensive imagery
* JSON-based structured output
* Simple command-line interface
* Easy to extend into multi-class moderation

## Project Structure

```text
image_toxicity_analyser/
│
├── analyze_image.py
├── .env
├── requirements.txt
├── README.md
└── test_images/
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd image_toxicity_analyser
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Requirements

* Python 3.10+
* Gemini API Key

Install required packages:

```bash
pip install google-genai pillow python-dotenv
```

## Setup

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=YOUR_API_KEY_HERE
```

## Usage

Run the application:

```bash
python analyze_image.py
```

Provide the image path when prompted:

```text
Enter image path:
test_images/sample.jpg
```

Example Output:

```text
========== ANALYSIS RESULT ==========
Classification : Toxic
Confidence     : 96%
Reason         : The image contains explicit adult content.
=====================================
```

## Future Improvements

* Multi-class classification

  * Hate Content
  * Violence
  * Adult Content
  * Offensive Memes
  * Self Harm
* Web interface using Flask
* Batch image scanning
* REST API support
* Confidence visualization dashboard
* Video toxicity analysis support

## Tech Stack

* Python
* Gemini Vision API
* Pillow
* python-dotenv

## Disclaimer

This project is intended for educational and research purposes related to content moderation and computer vision systems.

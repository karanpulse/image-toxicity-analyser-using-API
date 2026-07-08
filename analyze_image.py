from google import genai
from PIL import Image
from dotenv import load_dotenv
import os
import json

# Load environment variables from .env file
load_dotenv()

# Read API key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Add it to your .env file."
    )

# Create Gemini client
client = genai.Client(api_key=API_KEY)

# Ask user for image path
image_path = input("Enter image path: ").strip()

# Check whether image exists
if not os.path.exists(image_path):
    print("Image not found.")
    exit()

# Open image
image = Image.open(image_path)

# Prompt for Gemini
prompt = """
You are an image moderation AI.

Analyze the uploaded image and determine whether it is toxic or non-toxic.

Classify as TOXIC if the image contains:
- Violence
- Gore
- Hate symbols
- Adult or explicit content
- Harassment
- Offensive gestures
- Offensive memes
- Illegal activities
- Graphic disturbing content

Classify as NON_TOXIC if the image is normal and safe.

Return ONLY valid JSON in exactly this format:

{
    "classification": "Toxic",
    "confidence": 95,
    "reason": "Short explanation"
}

or

{
    "classification": "Non Toxic",
    "confidence": 98,
    "reason": "Short explanation"
}

Do not return markdown.
Do not use ```json.
Return only JSON.
"""

try:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[prompt, image]
    )

    result_text = response.text.strip()

    # Remove markdown formatting if Gemini adds it
    if result_text.startswith("```json"):
        result_text = (
            result_text
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

    result = json.loads(result_text)

    print("\n========== ANALYSIS RESULT ==========")
    print(f"Classification : {result['classification']}")
    print(f"Confidence     : {result['confidence']}%")
    print(f"Reason         : {result['reason']}")
    print("=====================================")

except json.JSONDecodeError:
    print("\nGemini did not return valid JSON.")
    print("Raw Response:")
    print(response.text)

except Exception as e:
    print(f"\nError: {e}")
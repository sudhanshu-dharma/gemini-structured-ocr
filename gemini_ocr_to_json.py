import os
import json
import argparse
from PIL import Image
import google.generativeai as genai


def parse_args():
    parser = argparse.ArgumentParser(description="Gemini OCR with structured output")
    parser.add_argument("--image", required=True, help="Path to input image")
    parser.add_argument("--output", default="ocr_output.json", help="Output JSON file")
    return parser.parse_args()


def main():
    args = parse_args()

    # Configure Gemini
    genai.configure(api_key=os.environ["GEMINI_API_KEY"])

    model = genai.GenerativeModel("gemini-2.0-flash")

    image = Image.open(args.image)

    prompt = """
    You are an OCR system for document images.

    Extract all readable text from the image and return it in the following JSON format ONLY:

    {
      "header": "text found in document header",
      "main_text": "main body text of the document",
      "footer": "text found in document footer"
    }

    Rules:
    - Header usually appears at the top of the page
    - Footer usually appears at the bottom (page numbers, notes, etc.)
    - Main text is everything in between
    - If a section is missing, return an empty string
    - Do not add explanations or extra text
    """

    response = model.generate_content([prompt, image])

    # Gemini sometimes returns JSON inside markdown, clean it
    raw_text = response.text.strip()

    if raw_text.startswith("```"):
        raw_text = raw_text.split("```")[1]

    structured_output = json.loads(raw_text)

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(structured_output, f, indent=2, ensure_ascii=False)

    print("✅ OCR extraction completed")
    print(f"📄 Output saved to: {args.output}")


if __name__ == "__main__":
    main()

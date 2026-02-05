# Gemini Structured OCR

Extract Header, Main Text, Footer from document images using Gemini Vision.

---

## Setup

```bash
pip install -r requirements.txt
export GEMINI_API_KEY="your_key"

RUN
python gemini_ocr_to_json.py \
  --image sample_page.jpg \
  --output ocr_result.json

Output
{
  "header": "",
  "main_text": "",
  "footer": ""
}

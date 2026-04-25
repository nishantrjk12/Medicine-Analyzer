import requests

def extract_text(image_path):
    url = "https://api.ocr.space/parse/image"

    payload = {
        "apikey": "helloworld",  # free key
        "language": "eng",
        "isOverlayRequired": False
    }

    try:
        with open(image_path, 'rb') as f:
            response = requests.post(
                url,
                files={"file": f},
                data=payload,
                timeout=10
            )

        result = response.json()

        # 🔍 Debug full response
        print("\n=== OCR RAW RESPONSE ===\n", result)

        # ❌ If OCR failed
        if not result.get("ParsedResults"):
            return ""

        parsed = result["ParsedResults"][0]

        # ❌ If no text found
        if not parsed.get("ParsedText"):
            return ""

        return parsed["ParsedText"]

    except Exception as e:
        print("OCR ERROR:", str(e))
        return ""
import requests
import urllib.parse

def get_rapidapi_data(medicine):
    try:
        # 🔥 Encode medicine name inside URL
        base_query = f"https://medicine-api3.p.rapidapi.com/?medicine={medicine}"
        encoded_url = urllib.parse.quote(base_query, safe='')

        url = f"https://medicine-api3.p.rapidapi.com/medicine?url={encoded_url}"

        headers = {
            "X-RapidAPI-Key": "596f0ea2b7mshbaaa9c4f434133fp1df922jsn5ffbe5c6cd0f",
            "X-RapidAPI-Host": "medicine-api3.p.rapidapi.com"
        }

        response = requests.get(url, headers=headers, timeout=10)
        data = response.json()

        print("\n=== RAPID API RESPONSE ===\n", data)

        # ⚠️ API structure is unclear → safe parsing
        return {
            "uses": str(data)[:300],
            "side_effects": "Not available",
            "warnings": "Not available"
        }

    except Exception as e:
        print("RapidAPI Error:", e)
        return {}
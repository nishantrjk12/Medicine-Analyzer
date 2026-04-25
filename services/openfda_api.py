import requests

BASE_URL = "https://api.fda.gov/drug/label.json"

def get_openfda_data(name):
    try:
        url = f"{BASE_URL}?search=openfda.generic_name:{name}&limit=1"
        res = requests.get(url).json()

        if "results" not in res:
            return {}

        r = res["results"][0]

        return {
            "uses": r.get("indications_and_usage", ["Not found"])[0][:300],
            "side_effects": r.get("adverse_reactions", ["Not found"])[0][:300],
            "warnings": r.get("warnings", ["Not found"])[0][:300]
        }

    except:
        return {}
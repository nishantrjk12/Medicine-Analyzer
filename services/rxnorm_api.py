import requests

BASE_URL = "https://rxnav.nlm.nih.gov/REST"

def get_rxnorm_data(name):
    try:
        # Step 1: get RXCUI
        rxcui_url = f"{BASE_URL}/rxcui.json?name={name}"
        res = requests.get(rxcui_url).json()

        if "idGroup" not in res or "rxnormId" not in res["idGroup"]:
            return None

        rxcui = res["idGroup"]["rxnormId"][0]

        # Step 2: get properties (name + type)
        prop_url = f"{BASE_URL}/rxcui/{rxcui}/properties.json"
        prop_res = requests.get(prop_url).json()

        name = prop_res["properties"]["name"]
        concept_type = prop_res["properties"]["tty"]

        return {
            "name": name,
            "rxcui": rxcui,
            "type": concept_type
        }

    except:
        return None
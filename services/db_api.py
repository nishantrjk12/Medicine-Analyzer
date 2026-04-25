import json

def get_local_data(name):
    try:
        with open("database/medicines.json") as f:
            data = json.load(f)
        return data.get(name.lower(), {})
    except:
        return {}
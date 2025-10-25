import json, os

DB_FILE = "shops.json"

def save_shop(shop, token):
    data = load_all()
    data[shop] = {"token": token}
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=2)

def get_token(shop):
    data = load_all()
    return data.get(shop, {}).get("token")

def load_all():
    if not os.path.exists(DB_FILE):
        return {}
    with open(DB_FILE, "r") as f:
        return json.load(f)

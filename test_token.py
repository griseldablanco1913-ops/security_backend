import os
import requests
from dotenv import load_dotenv

# Cargar credenciales del .env
load_dotenv()

CLIENT_ID = os.getenv("RELOADLY_CLIENT_ID")
CLIENT_SECRET = os.getenv("RELOADLY_CLIENT_SECRET")
AUTH_URL = "https://auth.reloadly.com/oauth/token"

try:
    r = requests.post(
        AUTH_URL,
        json={
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "grant_type": "client_credentials",
            "audience": "https://topups.reloadly.com"
        },
        timeout=10
    )
    r.raise_for_status()
    print("✅ Token obtenido correctamente:", r.json()["access_token"])
except requests.exceptions.RequestException as e:
    print("❌ Error obteniendo token:", e)
    print(r.text if 'r' in locals() else "")


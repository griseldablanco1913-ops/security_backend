import os
import requests
from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="API de Recargas RD")

CLIENT_ID = os.getenv("RELOADLY_CLIENT_ID")
CLIENT_SECRET = os.getenv("RELOADLY_CLIENT_SECRET")

AUTH_URL = "https://auth.reloadly.com/oauth/token"
AIRTIME_URL = "https://topups-sandbox.reloadly.com/topups"
OPERATORS_URL = "https://topups-sandbox.reloadly.com/operators?countryCode=DO"

def get_token():
    """Obtiene token de Reloadly y maneja errores"""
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
        return r.json()["access_token"]
    except requests.exceptions.RequestException as e:
        raise Exception(f"Error obteniendo token: {e}")

@app.get("/")
def root():
    return {"status": "API funcionando"}

@app.get("/operators")
def listar_operadores():
    """Lista operadores RD (Claro, Altice, Viva) con manejo de errores"""
    try:
        token = get_token()
        headers = {"Authorization": f"Bearer {token}"}
        r = requests.get(OPERATORS_URL, headers=headers, timeout=10)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        return {"error": str(e)}

@app.post("/recargar/airtime")
def recargar_airtime(phone: str, amount: float, operator_id: int):
    """Recarga minutos (airtime) con manejo de errores"""
    try:
        token = get_token()
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/com.reloadly.topups-v1+json"
        }
        payload = {
            "operatorId": operator_id,
            "amount": amount,
            "useLocalAmount": False,
            "customIdentifier": "recarga_test",
            "recipientPhone": {
                "countryCode": "DO",
                "number": phone
            }
        }
        r = requests.post(AIRTIME_URL, json=payload, headers=headers, timeout=10)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        return {"error": str(e)}



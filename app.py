import requests
import os 
from dotenv import load_dotenv


load_dotenv()

url = "https://api.openaq.org/v3/locations"

api_key = os.getenv("YOUR-OPENAQ-API-KEY")

header = {
    "X-API-Key": api_key
}

params = {
    "iso": "NP",
    "limit": 100
}

response = requests.get(url, headers = header, params = params)
response.raise_for_status()
results = response.json().get("results", [])
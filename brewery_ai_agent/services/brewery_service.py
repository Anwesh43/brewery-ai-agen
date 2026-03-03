from services.base_http_client import BaseHTTPClient
import os 
from dotenv import load_dotenv 

load_dotenv()

class BreweryService:
    def __init__(self):
        self.client = BaseHTTPClient(os.getenv("BREWERY_BASE_URL"))
    
    def getBreweries(self):
        data = self.client.getCall("breweries")
        result = []
        for d in data:
            brewery = {}
            brewery["id"] = d["id"]
            brewery["name"] = d["name"]
            brewery["city"] = d["city"]
            result.append(brewery)
        return result
        
    def getBrewery(self, id : str):
        data = self.client.getCall(f"breweries/{id}")
        return data 
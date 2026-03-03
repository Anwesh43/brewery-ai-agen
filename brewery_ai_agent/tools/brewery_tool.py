from services.brewery_service import BreweryService

breweryService = BreweryService()

def getBreweries():
    print("calling getBreweries tool")
    return breweryService.getBreweries()

def getBrewery(id : str):
    print("calling getBrewery tool")
    return breweryService.getBrewery(id)


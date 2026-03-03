from tools.brewery_tool import getBrewery, getBreweries
import time 

def testTools():
    print("Getting list of brweries")
    breweries = getBreweries()
    print("BREWERIES", breweries)
    time.sleep(5)
    for brewery in breweries:
        print("brewery data", brewery["id"])
        breweryData = getBrewery(brewery["id"])
        print("BREWERY_DATA", breweryData)
        time.sleep(2)


if __name__ == "__main__":
    testTools()
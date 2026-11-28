import requests
from datetime import datetime
from zoneinfo import ZoneInfo


def find_food_location(location, meal_name):

    # Forced Purdue's local timezone as the default is set to the local system's which was UTC for WSL 
    api = "https://api.hfs.purdue.edu/menus/v2/locations/" + location + "/" + datetime.now(ZoneInfo("America/Indiana/Indianapolis")).strftime('%Y-%m-%d')
    try:
        response = requests.get(api, timeout=15)
    except requests.RequestException:
        return "Could not connect to Purdue Dining API."
    
    if response.status_code == 200:
        data = response.json()
        
        food_items = {}

        for meal in data["Meals"]:
            if meal["Name"] == meal_name:
                for station in meal["Stations"]:
                    veg_items = []
                    for item in station["Items"]:
                        if item["IsVegetarian"] == True:
                            veg_items.append(item["Name"])
                    food_items[station["Name"]] = veg_items

        return food_items
    else:
       return "There was some issue with the API. Error code " + str(response.status_code)

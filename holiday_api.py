import requests

def get_holiday(country,year):
    url = f"https://date.nager.at/api/v3/PublicHolidays/{year}/{country}"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return None 

#Call function and store result
country_code = "KE"
year = 2026
public_holiday = get_holiday(country_code,year)

#Print results outside the function
if public_holiday:
    print(f"\n===Public Holidays for {country_code} in {year}===")
    for holiday in public_holiday:
           print(holiday["date"],"-",holiday["name"])
else:
        print("Could not retrieve public holidays")
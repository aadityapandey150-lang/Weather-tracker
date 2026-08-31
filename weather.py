import requests

city = str(input("Enter the city name: "))
api_key  = ""


api_url = "http://api.openweathermap.org/geo/1.0/direct"

parameters = {
    "q" : city ,
    "appid" : api_key
}


response = requests.get(
    api_url,
    params=parameters
)

data = response.json()

print(data)
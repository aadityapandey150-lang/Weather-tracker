import requests

city = str(input("Enter the city name: "))
api_key  = "e970c47160283e96887b5f5bce9f7fe5"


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
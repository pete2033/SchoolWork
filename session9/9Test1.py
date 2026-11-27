import requests
from datetime import datetime

response=requests.get("http://api.open-notify.org/iss-now.json")
print("Structured response", response.json())
print(response.status_code)
time=datetime.fromtimestamp(response.json()["timestamp"])
print(time)

response=requests.get("http://api.open-notify.org/astros.json")
print("Structured response", response.json())
print(response.status_code)
responseJSON=response.json()
i=0

while i < int(responseJSON["number"]):
    if responseJSON["people"][i]["craft"]=="ISS":
        print(responseJSON["people"][i]["name"])
    i=i+1
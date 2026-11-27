import requests

response=requests.get("https://api.nasa.gov/DONKI/notifications?startDate=2026-11-26&endDate=2026-11-27&type=all&api_key=zGfLDgmPCh8wk9FCzWgNHTqT6wQgNdPngLmfkt8C")
print(response.json())
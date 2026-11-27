import requests

response=requests.get("https://jsonplaceholder.typicode.com/todos/201")
print(response.json())


postData= {"userId":1, "id":1, "title":"buy milk","completed":False}
give=requests.post("https://jsonplaceholder.typicode.com/todos", json=postData)
print(give.status_code)
print(give.json())

import requests
url_api = 'https://jsonplaceholder.typicode.com/posts/1'
usa_req = requests.get(url_api)
usa_json = usa_req.json()

print(usa_json)
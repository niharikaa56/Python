import requests

response = requests.get("https://api.github.com")
print(response.status_code)   # shows status like 200
print(response.text)          # shows website data
response.status_code   # status code (200 = success)
response.text          # response as text
response.json()        # response as JSON (if available)
response.headers       # headers info




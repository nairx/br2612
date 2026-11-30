import requests 
# url = "http://localhost:3000/api/products"
# url = "https://jsonplaceholder.typicode.com/users"
url = "http://localhost:8000/api/products"
try:
    response = requests.get(url)
    print(response.text)
except requests.exceptions.ConnectionError:
    print("Unable to connect to Server")
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.HTTPError as e:
    print("HTTP Error ",e)
except requests.exceptions.RequestException as e:
    print("Request Failed",e)


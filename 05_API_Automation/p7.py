import requests 
url = "http://localhost:3000/api/products"
response = requests.get(url)
assert response.status_code == 200
products = response.json()
assert len(products) > 0
for product in products:
    assert "rating" in product
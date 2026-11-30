import requests
url = "http://localhost:3000/api/products"

def test_get_products():
    response = requests.get(url)
    assert response.status_code == 200

def test_get_invalid_product():
    response = requests.delete(url+"/999")
    assert response.status_code == 404
import requests

def get_device(device_id):
    url = f"https://jsonplaceholder.typicode.com/users/{device_id}"
    response = requests.get(url)
    return response.json()

import requests 

BASE_URL = 'https://jsonplaceholder.typicode.com'

def get_todo(todo_id: int) -> dict:
    url = f"{BASE_URL}/todos/{todo_id}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()

def get_user_id(user_id: int) -> list[dict]:
    response = requests.get(f"{BASE_URL}/todos", params = {"userId": user_id})
    response.raise_for_status()
    return response.json()
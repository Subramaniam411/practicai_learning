from client import get_todo, get_user_id
import requests

#task_id = input("Enter the task ID: ")
user_id = input("Enter the user ID: ")


'''
try:
   task = get_todo(task_id)
   print(task)

except requests.exceptions.RequestException as e:
   print(f"An error occurred: {e}")
'''

tasks = get_user_id(user_id)

print(tasks)
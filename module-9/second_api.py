# Scott Young
# CSD 325 - Module 9.2: APIs
# Second API - JSONPlaceholder

import requests
import json

response = requests.get(
    "https://jsonplaceholder.typicode.com/users",
    timeout=15
)

print("Status code:", response.status_code)

data = response.json()

print("\nOriginal JSON response:")
print(data)

# Format the JSON response for readability
def jprint(obj):
    text = json.dumps(obj, sort_keys=True, indent=4)
    print(text)


print("\nFormatted JSON response:")
jprint(data)
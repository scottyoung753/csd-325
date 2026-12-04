# Scott Young
# CSD 325 - Module 9: API Tutorial

import requests
import json

try:
    response = requests.get(
        "http://api.open-notify.org/astros.json",
        timeout=15
    )
    print("Status code:", response.status_code)
    data = response.json()
    print(data)

except requests.exceptions.RequestException as error:
    print("Connection failed:", error)

# Create a formatted string of the Python JSON object
def jprint(obj):
    text = json.dumps(obj, sort_keys=True, indent=4)
    print(text)


try:
    response = requests.get(
        "http://api.open-notify.org/astros.json",
        timeout=15
    )

    print("Status code:", response.status_code)

    if response.status_code == 200:
        print("\nOriginal JSON response:")
        print(response.json())

        print("\nFormatted JSON response:")
        jprint(response.json())

except requests.exceptions.RequestException as error:
    print("Connection failed:", error)

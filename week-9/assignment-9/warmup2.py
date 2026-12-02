import requests

url = "https://api.agify.io/?name=michael"
response = requests.get(url)
# print("Status code:", response.status_code)

data = response.json()
try:
    print(f'Name: {data["name"]} \nAge: {data["age"]} ')
    print(f'Birthday : {data["birthday"]}')
except KeyError:
    print(f'Birthday : Not available')
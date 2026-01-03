import hashlib
import json
import requests 

key = ''
with open(".env") as env:
    for line in env:
        line = line.strip()

        name, API_KEY = line.split("=")
        if(name == 'NASA_KEY'):
            key = API_KEY
            break

if(key == ''):
    print('please create .env file and put NASA key in it')
    print('NASA_KEY=YOUR_KEY')
    print('Generate a key here: https://api.nasa.gov/')
    exit()

headers = {"Authorization": f"Bearer {key}"}
url = 'https://api.nasa.gov/planetary/apod?'
url = url + 'api_key='+key
url = url + '&date=' + '2000-02-26'

response = requests.get(url)

if response.status_code == 200:
    print(f"status Code: {response.status_code}")
    activeParse = response.text
    activeParse = activeParse.strip()
    activeParse = activeParse.replace('{',"")
    activeParse = activeParse.replace('}',"")
    activeParse = activeParse.split(',')
    print(activeParse[-1].split(':'))
else:
    print(f"Request faild with: {response.status_code}" )

exampleHasher = hashlib.sha256()
exampleHasher.update(b"1")


print(exampleHasher.digest())
print(exampleHasher.hexdigest())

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
            print(f"api_key found: {key}")

headers = {"Authorization": f"Bearer {key}"}
url = 'https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+*+from+tables&format=json'

request_example = 'https://exoplanetarchive.ipac.caltech.edu/cgi-bin/nstedAPI/nph-nstedAPI?&table=exoplanets&format=ipac&where=pl_kepflag=1'

response = requests.get(url,headers)

if response.status_code == 200:
    print(f"status Code: {response.status_code}")
    print(f"Response as JSON (Dictionary): {response.text}")
else:
    print(f"Request faild with: {response.status_code}" )

exampleHasher = hashlib.sha256()
exampleHasher.update(b"1")


print(exampleHasher.digest())
print(exampleHasher.hexdigest())

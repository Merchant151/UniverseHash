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
            break
if(key == ''):
    print('please create .env file and put NASA key in it')
    print('NASA_KEY=YOUR_KEY')
    print('Generate a key here: https://api.nasa.gov/')
    exit()

headers = {"Authorization": f"Bearer {key}"}
#url = 'https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+*+from+tables&format=json'
url = 'https://api.nasa.gov/planetary/apod?'
url = url + 'api_key='+key
url = url + '&date=' + '2000-02-26'

#request_example = 'https://exoplanetarchive.ipac.caltech.edu/cgi-bin/nstedAPI/nph-nstedAPI?&table=exoplanets&format=ipac&where=pl_kepflag=1'

response = requests.get(url)

if response.status_code == 200:
    print(f"status Code: {response.status_code}")
    print(f"Response as JSON (Dictionary): {response.text}")
else:
    print(f"Request faild with: {response.status_code}" )

exampleHasher = hashlib.sha256()
exampleHasher.update(b"1")


print(exampleHasher.digest())
print(exampleHasher.hexdigest())

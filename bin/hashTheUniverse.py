import hashlib
import json
from time import sleep
from re import match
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

print('Welcome to UniverseHash lets create your unique Universe Hash!')
hashDate = '2000-02-26'
while(True):
    sleep(1)
    print('Please choose any date after June 16th 1995.')
    print('Enter a unique date in the format of YYYY-MM-DD or type (d)efault')
    print('input: ',end='')
    usrIn = input()
    usrIn = usrIn.lower()
    pattern = r'^\d{4}-\d{2}-\d{2}$'
    if(usrIn == 'd' or usrIn == "default"):
        print(f'Using Date {hashDate}')
        sleep(1)
        break
    elif(match(pattern,usrIn)):
        hashDate = usrIn
        print(f'Using Date {hashDate}')
        sleep(1)
        break
    print('improper fomrat: try d or 2021-12-13')


headers = {"Authorization": f"Bearer {key}"}
url = 'https://api.nasa.gov/planetary/apod?'
url = url + 'api_key='+key
url = url + '&date=' + hashDate

response = requests.get(url)

if response.status_code == 200:
    activeParse = response.text
    activeParse = activeParse.strip()
    activeParse = activeParse.replace('{',"")
    activeParse = activeParse.replace('}',"")
    activeParse = activeParse.split(',')
    fileUrl = activeParse[-1].split(':',1)[-1].split('"')[1] 
    print(f"image to hash found at: ")
    imgRes = requests.get(fileUrl)
    if imgRes.status_code == 200:
        with open("img_"+hashDate+"."+str(fileUrl[-3:]),'wb+') as image:
            image.write(imgRes.content)

    else: 
        print('Error in getting NASA image! exiting!')
        exit()
elif response.status_code == 504: 
    print('NASA API is not available likely maintenece please try again Later')
    exit()
else:
    print(f"Request faild with: {response.status_code}" )
    exit()


exampleHasher = hashlib.sha256()
exampleHasher.update(imgRes.content)
universeHash = exampleHasher.hexdigest()
shortHash = universeHash[-5:]

print('This is your UniverseHash! This number will never change for as long as you are in this universe. (and for as long as Nasa hosts these images) ')
print(f"UniverseHash: {universeHash}")
print(f"Shortened Hash: {shortHash} (last five digits)")

# UniverseHash

Hash The Universe! 

## Description

Have you ever needed to confirm that you are in the same universe? With this project you can do that by createing a hash of data that could only exist in this universe! 

I created this project out of a curiosity about the SHA-256 hashing algorithm. An algorithm which most digital security in the modern age relies on. This project when run lets you pick a date and return an image from NASA's a picture of the day API. It will then download and hash that picture returning a hash that will never change for as long as the API is hosted by NASA. 

This project was a great learning experence in practicing Python API usage and hashing with SHA.

## Getting Started

### Dependencies

* Python
* requests (pip)

### Installing

* I did not package this code together so you may need do the following:
    * configure an API key
    * setup a new environment
    * install dependencies

Please generate an api key here https://api.nasa.gov/ and place it in a ./bin/.env file like so: 
```
NASA_KEY=<YOUR_KEY>
```

```bash 
python -m venv univenv
#activate env on windows
./univenv/Scripts/activate
#or mac and linux
source ./venv/bin/activate
pip install requests
```

### Executing program

* Once setup is complete run the program from a terminal in the bin folder
```
$ python hashTheUniverse.py

```

* Then just enter in a date or the letter d for the hash of the Nasa picture of the day for that date. 

* Thats all there is to it, Enjoy!

## Authors

Contributors

[Merchant151](https://github.com/merchant151)


## License

This project is licensed under the MIT License - see the [LICENSE](./LICENSE) file for details

## Acknowledgments

Inspiration for this project from the Reubster himself:
* [Reuben](https://github.com/reubmassaquoi)


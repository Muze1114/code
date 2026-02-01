#!/PyLearning/Pluralsight/py_sysadmin/venv/experiment/bin/python
#####!/usr/bin/env python

import os # to get environment variable
import requests
import sys # to get clean exit

from argparse import ArgumentParser

parser = ArgumentParser(description='Get the current weather information for your zipcode')
parser.add_argument('zip', help='zip/postal code to get weather for')
parser.add_argument('--country', default='es', help='country zip/postal beongs to, default is "es"')

args = parser.parse_args() # to get the argument

api_key = os.getenv("OWM_API")

if not api_key:
    print("Error: no 'OWN_API' provided")
    sys.exit(1)

url = f"https://api.openweathermap.org/data/2.5/weather?zip={args.zip},{args.country}&appid={api_key}"

res = requests.get(url)

if res.status_code != 200:
    print(f"Error talking to weather provider: {res.status_code}")
    sys.exit(1)

print(res.json())

import requests
import json


def find_category(url: str) -> str:
    response = requests.get(url)
    with open(response, 'r') as info_file:
        data = json.load(info_file)

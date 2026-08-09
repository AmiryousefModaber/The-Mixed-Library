import requests
import json


def find_category(url: str) -> str:
    response = requests.get(url)
    if response.status_code == 200:
        try:
            with open(response, 'r') as info_file:
                data = json.load(info_file)

        except:
            return 'Bad Request'

    else:
        return 'Bad Request'

    

import requests


def find_category(url: str) -> str:
    response = requests.get(url)
    if response.status_code == 200:
        try:
            data = response.json()

            categoris = dict()
            if data == []:
                return "I can't recognize it"

            else:
                for book in data:
                    categoris[book['category']] = categoris.get(book['category'], 0) + 1

                if len(categoris.keys()) == 1:
                    return data[0]['category']

                else:
                    return "I can't recognize it"

        except:
            return 'Bad Request'

    else:
        return 'Bad Request'

    

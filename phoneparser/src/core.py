import json


def get_data():
    with open('./phoneparser/data/data.json', 'r', encoding='utf-8') as f:
        return json.load(f)  # json.load() читает весь файл и парсит

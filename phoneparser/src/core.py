import json
import os


def get_data(path=None):
    if path is None:
        path = os.path.join(os.path.dirname(__file__),
                            '..', 'data', 'data.json')

    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

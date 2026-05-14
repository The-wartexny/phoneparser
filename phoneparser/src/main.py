from colorama import *

# imports
try:
    from .core import get_data
except ValueError:
    from core import get_data


class PhoneParser:
    def __init__(self, data_path=None):
        self.data = get_data(data_path) if data_path else get_data()
        self._cache = {}

    def parse(self, phone):
        if phone in self._cache:
            return self._cache[phone]

        phone_str = str(phone)
        if not phone_str.startswith('+'):
            phone_str = '+' + phone_str
        phone_str = phone_str.replace(' ', '')

        matches = []
        for item in self.data:
            code = item.get('Код', '').replace(' ', '')
            if code and phone_str.startswith(code):
                matches.append((len(code), item))

        if not matches:
            return None

        matches.sort(key=lambda x: x[0], reverse=True)
        best_item = matches[0][1]

        result = {
            'operator': best_item.get('Оператор', 'Неизвестно'),
            'region': best_item.get('Регион', 'Неизвестно'),
            'city': best_item.get('Город', '')
        }

        self._cache[phone] = result
        return result

    def parse_batch(self, phones):
        results = {}
        for phone in phones:
            results[phone] = self.parse(phone)
        return results

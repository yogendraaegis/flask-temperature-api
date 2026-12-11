import unittest

from app import app


class TemperatureTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_conversions(self):
        for value, source, target, expected in [(32, 'f', 'c', 0), (0, 'c', 'k', 273.15), (0, 'k', 'f', -459.67)]:
            with self.subTest(source=source, target=target):
                response = self.client.get('/convert', query_string={'value': value, 'from': source, 'to': target})
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.json['result'], expected)

    def test_invalid_input(self):
        for query in ['value=NaN&from=c&to=f', 'value=-1&from=k&to=c', 'value=0&from=x&to=c', 'from=c&to=k']:
            with self.subTest(query=query):
                self.assertEqual(self.client.get('/convert?' + query).status_code, 400)

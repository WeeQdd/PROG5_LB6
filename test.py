import unittest
from lb6 import CurrenciesLst, SingletonMeta, ConcreteDecoratorJSON, ConcreteDecoratorCSV

class TestCurrenciesLst(unittest.TestCase):
    def test_singleton_property(self):
        # Тестируем, что CurrenciesLst является синглтоном
        instance1 = CurrenciesLst()
        instance2 = CurrenciesLst()
        self.assertEqual(instance1, instance2)

    def test_get_currencies(self):
        # Тестируем, что get_currencies возвращает список словарей
        currencies_lst = CurrenciesLst()
        result = currencies_lst.get_currencies(['R01035', 'R01335', 'R01700J'])
        self.assertIsInstance(result, list)
        self.assertIsInstance(result[0], dict)

    def test_get_currencies_ids_lst(self):
        # Тестируем, что get_currencies_ids_lst возвращает список идентификаторов валют
        currencies_lst = CurrenciesLst()
        currencies_lst.set_currencies_ids_lst(['R01035', 'R01335', 'R01700J'])
        result = currencies_lst.get_currencies_ids_lst()
        self.assertIsInstance(result, list)
        self.assertEqual(result, ['R01035', 'R01335', 'R01700J'])

    def test_get_last_request_time(self):
        # Тестируем, что get_last_request_time возвращает время последнего запроса
        currencies_lst = CurrenciesLst()
        currencies_lst.set_last_request_time(1643723400)
        result = currencies_lst.get_last_request_time()
        self.assertEqual(result, 1643723400)

class TestConcreteDecoratorJSON(unittest.TestCase):
    def test_get_currencies(self):
        # Тестируем, что get_currencies возвращает строку в формате JSON
        currencies_lst = CurrenciesLst()
        json_decorator = ConcreteDecoratorJSON(currencies_lst)
        result = json_decorator.get_currencies(['R01035', 'R01335', 'R01700J'])
        self.assertIsInstance(result, str)
        self.assertTrue(result.startswith('['))

class TestConcreteDecoratorCSV(unittest.TestCase):
    def test_get_currencies(self):
        # Тестируем, что get_currencies возвращает строку в формате CSV
        currencies_lst = CurrenciesLst()
        csv_decorator = ConcreteDecoratorCSV(currencies_lst)
        result = csv_decorator.get_currencies(['R01035', 'R01335', 'R01700J'])
        self.assertIsInstance(result, str)
        self.assertTrue(result.startswith('CharCode,Name,Value\n'))

if __name__ == '__main__':
    unittest.main()
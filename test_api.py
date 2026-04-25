import unittest
import json
from main import app

class CalculatorApiTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_add(self):
        response = self.app.post('/api/add', 
                                 data=json.dumps({'a': 5, 'b': 3}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['result'], 8)

    def test_subtract(self):
        response = self.app.post('/api/subtract', 
                                 data=json.dumps({'a': 10, 'b': 4}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['result'], 6)

    def test_multiply(self):
        response = self.app.post('/api/multiply', 
                                 data=json.dumps({'a': 6, 'b': 7}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['result'], 42)

    def test_divide(self):
        response = self.app.post('/api/divide', 
                                 data=json.dumps({'a': 12, 'b': 3}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['result'], 4)

    def test_divide_by_zero(self):
        response = self.app.post('/api/divide', 
                                 data=json.dumps({'a': 12, 'b': 0}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(data['error'], 'Division by zero')

    def test_power(self):
        response = self.app.post('/api/power', 
                                 data=json.dumps({'a': 2, 'b': 3}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['result'], 8)

    def test_sqrt(self):
        response = self.app.post('/api/sqrt', 
                                 data=json.dumps({'a': 9}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['result'], 3)

    def test_sqrt_negative(self):
        response = self.app.post('/api/sqrt', 
                                 data=json.dumps({'a': -1}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(data['error'], 'Cannot calculate square root of a negative number')

    def test_scientific_sin(self):
        response = self.app.post('/api/scientific/sin', 
                                 data=json.dumps({'a': 90}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertAlmostEqual(data['result'], 1.0)

    def test_scientific_cos(self):
        response = self.app.post('/api/scientific/cos', 
                                 data=json.dumps({'a': 0}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertAlmostEqual(data['result'], 1.0)

    def test_scientific_tan(self):
        response = self.app.post('/api/scientific/tan', 
                                 data=json.dumps({'a': 45}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertAlmostEqual(data['result'], 1.0)

    def test_scientific_tan_undefined(self):
        response = self.app.post('/api/scientific/tan', 
                                 data=json.dumps({'a': 90}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(data['error'], 'Tangent is undefined for this angle')

    def test_scientific_log(self):
        response = self.app.post('/api/scientific/log', 
                                 data=json.dumps({'a': 100}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertAlmostEqual(data['result'], 2.0)

    def test_scientific_ln(self):
        import math
        response = self.app.post('/api/scientific/ln', 
                                 data=json.dumps({'a': math.e}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertAlmostEqual(data['result'], 1.0)

    def test_scientific_log_invalid(self):
        response = self.app.post('/api/scientific/log', 
                                 data=json.dumps({'a': 0}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(data['error'], 'Logarithm of non-positive number')

if __name__ == '__main__':
    unittest.main()

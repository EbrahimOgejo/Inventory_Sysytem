import unittest
from app import app

class TestAPI(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_get_inventory(self):
        response = self.client.get('/inventory')
        self.assertEqual(response.status_code, 200)

    def test_add_item(self):
        response = self.client.post('/inventory', json={
            "product_name": "Test Product",
            "brand": "Test Brand",
            "price": 100,
            "stock": 10,
            "ingredients": "Test"
        })
        self.assertEqual(response.status_code, 201)

if __name__ == "__main__":
    unittest.main()

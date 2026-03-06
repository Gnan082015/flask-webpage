
import unittest
from webpage import app   # import your flask app

class FlaskAppTestCase(unittest.TestCase):

    # setup test client
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    # Test Home Route
    def test_home(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Welcome to My Flask Web Application!", response.data)

    # Test About Route
    def test_about(self):
        response = self.app.get('/about')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"This is the About Page.", response.data)

    # Test Contact Route
    def test_contact(self):
        response = self.app.get('/contact')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Contact us at: example@email.com", response.data)

    # Test Dynamic Route
    def test_user(self):
        response = self.app.get('/user/Gnani')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Hello Gnani, Welcome to Flask!", response.data)

if __name__ == '__main__':
    unittest.main()
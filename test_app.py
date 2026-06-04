import unittest
import requests

BASE_URL = 'http://127.0.0.1:5000/api/links'

class TestLinkBoardAPI(unittest.TestCase):

    def test_post_link(self):
        response = requests.post(BASE_URL, json={'title': 'Test Link', 'url': 'http://test.com'})
        self.assertEqual(response.status_code, 201)
        self.assertIn('message', response.json())

    def test_get_links(self):
        response = requests.get(BASE_URL)
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.json(), list)

    def test_delete_link(self):
        # Adding a test link to ensure there's a link to delete
        add_response = requests.post(BASE_URL, json={'title': 'Delete Link', 'url': 'http://delete.com'})
        self.assertEqual(add_response.status_code, 201)
        added_link = requests.get(BASE_URL).json()[0]
        link_id = added_link['id']

        # Deleting the test link
        delete_response = requests.delete(f'{BASE_URL}/{link_id}')
        self.assertEqual(delete_response.status_code, 200)
        self.assertIn('message', delete_response.json())

if __name__ == '__main__':
    unittest.main()
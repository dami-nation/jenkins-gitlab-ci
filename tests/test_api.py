import json
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import urlopen

from app import Handler, ThreadingHTTPServer


class RoomApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever)
        cls.thread.start()
        cls.url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join()
        cls.server.server_close()

    def test_rooms(self):
        with urlopen(self.url + "/rooms") as result:
            self.assertEqual(json.load(result), {"available": 8})

    def test_readiness(self):
        with urlopen(self.url + "/health") as result:
            self.assertTrue(json.load(result)["ready"])

    def test_unknown_route(self):
        with self.assertRaises(HTTPError) as result:
            urlopen(self.url + "/missing")
        self.assertEqual(result.exception.code, 404)

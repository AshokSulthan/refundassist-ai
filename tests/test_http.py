import json
import threading
import unittest
import urllib.request
import urllib.error
from http.server import ThreadingHTTPServer
from app import Handler

class HTTPTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f'http://127.0.0.1:{cls.server.server_port}'
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown(); cls.server.server_close(); cls.thread.join()
    def post(self, ticket, origin=None):
        headers={'Content-Type':'application/json'}
        if origin: headers['Origin']=origin
        req=urllib.request.Request(self.base+'/api/analyze',data=json.dumps({'mode':'demo','ticket':ticket}).encode(),headers=headers)
        return urllib.request.urlopen(req, timeout=5)
    def test_static_and_config(self):
        for path in ('/','/style.css','/app.js','/api/config'):
            with self.subTest(path=path), urllib.request.urlopen(self.base+path,timeout=5) as response:
                self.assertEqual(response.status,200); self.assertTrue(response.read())
    def test_conflict(self):
        with self.post({'days':20,'category':'clearance','condition':'verified_defective'}) as response:
            self.assertEqual(json.load(response)['status'],'ESCALATE')
    def test_invalid(self):
        with self.assertRaises(urllib.error.HTTPError) as error: self.post({'days':-1})
        self.assertEqual(error.exception.code,400)
    def test_cross_origin(self):
        with self.assertRaises(urllib.error.HTTPError) as error: self.post({},'https://example.com')
        self.assertEqual(error.exception.code,403)


import unittest
import json
import base64
import hashlib
import urllib.parse
import uuid


class TestDevKit(unittest.TestCase):

    def test_json_formatter(self):
        data = '{"name":"Lucky","age":17}'
        result = json.dumps(json.loads(data), indent=4)
        self.assertIn('"name": "Lucky"', result)

    def test_base64_encode_decode(self):
        text = "Hello Developer"
        encoded = base64.b64encode(text.encode()).decode()
        decoded = base64.b64decode(encoded).decode()
        self.assertEqual(decoded, text)

    def test_url_encode_decode(self):
        text = "Hello World!"
        encoded = urllib.parse.quote(text)
        decoded = urllib.parse.unquote(encoded)
        self.assertEqual(decoded, text)

    def test_text_conversion(self):
        self.assertEqual("hello".upper(), "HELLO")
        self.assertEqual("HELLO".lower(), "hello")
        self.assertEqual("hello world".title(), "Hello World")
        self.assertEqual("hello"[::-1], "olleh")

    def test_sha256(self):
        result = hashlib.sha256(b"hello").hexdigest()
        self.assertEqual(
            result,
            "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
        )

    def test_uuid(self):
        generated = uuid.uuid4()
        self.assertIsInstance(generated, uuid.UUID)


if __name__ == "__main__":
    unittest.main()

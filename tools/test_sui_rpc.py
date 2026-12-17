import unittest
from unittest import mock
import sui_rpc


class T(unittest.TestCase):
    def test_conversion(self):
        self.assertEqual(sui_rpc.mist_to_sui("1500000000"), 1.5)

    def test_error_raises(self):
        resp = mock.MagicMock()
        resp.__enter__.return_value = resp
        resp.read.return_value = b'{"error": {"code": -1}}'
        with mock.patch("urllib.request.urlopen", return_value=resp), mock.patch("json.load", return_value={"error": 1}):
            with self.assertRaises(RuntimeError):
                sui_rpc.call("x")


if __name__ == "__main__":
    unittest.main()

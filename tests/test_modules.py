import unittest

from modules.encoding_tools import decode_base64, decode_hex, encode_base64, encode_hex


class EncodingToolsTests(unittest.TestCase):
    def test_base64_round_trip(self):
        text = "CCNA 1 - café"
        self.assertEqual(decode_base64(encode_base64(text)), text)

    def test_hex_round_trip(self):
        text = "CCNA 1 - café"
        self.assertEqual(decode_hex(encode_hex(text)), text)

    def test_invalid_base64_is_rejected(self):
        with self.assertRaises(ValueError):
            decode_base64("%%%")

    def test_invalid_hex_is_rejected(self):
        with self.assertRaises(ValueError):
            decode_hex("ABC")
        with self.assertRaises(ValueError):
            decode_hex("ZZ")

    def test_empty_input_decodes_as_empty_text(self):
        self.assertEqual(decode_hex(""), "")
        self.assertEqual(decode_base64(""), "")


if __name__ == "__main__":
    unittest.main()

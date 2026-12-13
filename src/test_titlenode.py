import unittest
from titlenode import extract_title

class TestExtractTitle(unittest.TestCase):
    def test_base(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_space(self):
        self.assertEqual(extract_title("# Hello.     "), "Hello.")

    def test_wrld(self):
        page = """
## false header
#Real header
##### Nothing
*you good?*
# Hello!
To you whoever you are
go fart away you prick..
Kidding! I eat worms.
*shitself to death*
"""
        self.assertEqual(extract_title(page), "Hello!")

    def test_fail(self):
        with self.assertRaises(ValueError):
            extract_title("## Hell Nah!")

    def test_void(self):
        with self.assertRaises(ValueError):
            extract_title("")

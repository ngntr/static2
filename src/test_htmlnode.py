#!/usr/bin/env python3

import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_to_html_error(self):
        self.assertRaises(NotImplementedError, HTMLNode().to_html)
    
    def test_props_test_1(self):
        node = HTMLNode(tag = "a", value = "Test", children = None, props = None).props_to_html()
        self.assertEqual(node, "")

    def test_props_test_2(self):
        node = HTMLNode(tag = "a", value = "Test", children = None, props = {"href": "google.de", "alt": "Test"}).props_to_html()
        self.assertEqual(node, "href=google.de alt=Test")

if __name__ == "__main__":
    unittest.main()

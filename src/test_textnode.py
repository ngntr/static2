#!/usr/bin/env python3
import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text node", TextType.BOLD_TEXT)
        self.assertEqual(node, node2)

    def test_eq_url(self):
        node = TextNode("Text", TextType.LINK_TEXT,"https://google.de")
        node2 = TextNode("Text", TextType.LINK_TEXT,"https://google.de")
        self.assertEqual(node, node2)

    def test_eq_url_none(self):
        node = TextNode("Text", TextType.LINK_TEXT, None)
        node2 = TextNode("Text", TextType.LINK_TEXT)
        self.assertEqual(node, node2)
    
    def test_not_eq_text(self):
        node = TextNode("", TextType.PLAIN_TEXT)
        node2 = TextNode("n", TextType.PLAIN_TEXT)
        self.assertNotEqual(node, node2)

    def test_not_eq_type(self):
        node = TextNode("n", TextType.BOLD_TEXT)
        node2 = TextNode("n", TextType.PLAIN_TEXT)
        self.assertNotEqual(node, node2)
 
    def test_not_eq_url(self):
        node = TextNode("n", TextType.PLAIN_TEXT,"https://google.de")
        node2 = TextNode("n", TextType.PLAIN_TEXT)
        self.assertNotEqual(node, node2)

if __name__ == "__main__":
    unittest.main()

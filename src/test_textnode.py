#!/usr/bin/env python3
import unittest
from textnode import TextNode, TextType, text_node_to_html_node, split_nodes_delimiter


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

    def test_text(self):
        node = TextNode("This is a text node", TextType.PLAIN_TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_text_bold(self):
        node = TextNode("Test",TextType.BOLD_TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "Test")

    def test_split_by_delimiter(self):
        node_list = [TextNode("This is a **bold** Test", TextType.PLAIN_TEXT)]
        result = split_nodes_delimiter(node_list,"**",TextType.BOLD_TEXT)
        self.assertEqual(len(result), 3)
        self.assertEqual(result, [TextNode("This is a ", TextType.PLAIN_TEXT), TextNode("bold", TextType.BOLD_TEXT), TextNode(" Test", TextType.PLAIN_TEXT)])








if __name__ == "__main__":
    unittest.main()

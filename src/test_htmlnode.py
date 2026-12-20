#!/usr/bin/env python3

import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_to_html_error(self):
        self.assertRaises(NotImplementedError, HTMLNode().to_html)
    
    def test_props_test_1(self):
        node = HTMLNode(tag = "a", value = "Test", children = None, props = None).props_to_html()
        self.assertEqual(node, "")

    def test_props_test_2(self):
        node = HTMLNode(tag = "a", value = "Test", children = None, props = {"href": "google.de", "alt": "Test"}).props_to_html()
        self.assertEqual(node, ' href="google.de" alt="Test"')

class TestLeafNode(unittest.TestCase):

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Test", {"href":"www.google.de", "color":"red"})
        self.assertEqual(node.to_html(), '<a href="www.google.de" color="red">Test</a>')

class TestParentNode(unittest.TestCase):

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild", {"help":"me"})
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node], {"href":"Test.de"})
        self.assertEqual(
            parent_node.to_html(),
            '<div href="Test.de"><span><b help="me">grandchild</b></span></div>',
        )
    def test_value_error(self):
        self.assertRaises(ValueError, ParentNode("",[LeafNode("a","Test")]).to_html)


if __name__ == "__main__":
    unittest.main()

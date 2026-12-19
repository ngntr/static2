#!/usr/bin/env python3
from textnode import TextType, TextNode
from htmlnode import LeafNode, HTMLNode

def main():
    Testnode = TextNode("test", TextType.PLAIN_TEXT)
    print(Testnode)
    Testnode_2 = LeafNode("a", "Test", {"href":"google.de"})
    print(Testnode_2)
    Testnode_3 = HTMLNode("p","Test", [Testnode_2])
    print(Testnode_3)
main()

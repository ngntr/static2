#!/usr/bin/env python3
from enum import Enum
from htmlnode import LeafNode

class TextType(Enum):
    PLAIN_TEXT = "plain"
    BOLD_TEXT = "bold"
    ITALIC_TEXT = "italic"
    CODE_TEXT = "code"
    LINK_TEXT = "link"
    IMAGE_OBJECT = "image"

class TextNode:
    def __init__(self, text: str, text_type: TextType, url: str = None) -> None:
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other: TextNode) -> bool:
        return True if self.text == other.text and self.text_type == other.text_type and self.url == other.url else False

    def __repr__(self) -> str:
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"

def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    if not isinstance(text_node.text_type, TextType):
        raise Exception("This TextType is undefined")

    match text_node.text_type:
        case TextType.PLAIN_TEXT:
            return LeafNode(None, text_node.text)
        
        case TextType.BOLD_TEXT:
            return LeafNode("b", text_node.text)

        case TextType.ITALIC_TEXT:
            return LeafNode("i", text_node.text)

        case TextType.CODE_TEXT:
            return LeafNode("code", text_node.text)

        case TextType.LINK_TEXT:
            return LeafNode("a", text_node.text, {"href":text_node.url})

        case TextType.IMAGE_OBJECT:
            return LeafNode("img", "", {"src":text_node.url, "alt":text_node.text})

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    result = []
    for node in old_nodes:
        split_str = node.text.split(delimiter)
        if len(split_str) == 1:
            result.append(node)
            continue
        for idx in range(len(split_str)):
            if not idx % 2:
                result.append(TextNode(split_str[idx], node.text_type))
            else:
                result.append(TextNode(split_str[idx], text_type))
    return result

            











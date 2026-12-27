#!/usr/bin/env python3
import re
from textnode import TextNode, TextType
from htmlnode import LeafNode

def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    reg_image = r"\!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    result = re.findall(reg_image, text)
    return result

def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    reg_link = r"(?<!\!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    result = re.findall(reg_link, text)
    return result

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    result = []
    for node in old_nodes:
        text = node.text
        extract_image = extract_markdown_images(text)
        if not extract_image:
            result.append(node)
            continue
        for tup in extract_image:
            parts = text.split(f"![{tup[0]}]({tup[1]})", maxsplit = 1)
            if parts[0]:
                result.append(TextNode(parts[0], node.text_type, node.url))
            result.append(TextNode(tup[0], TextType.IMAGE_OBJECT, tup[1]))
            text = parts[1]
        if text:
            result.append(TextNode(text, node.text_type, node.url))
    return result


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    result = []
    for node in old_nodes:
        text = node.text
        extract_link = extract_markdown_links(text)
        if not extract_link:
            result.append(node)
            continue
        for tup in extract_link:
            parts = text.split(f"[{tup[0]}]({tup[1]})", maxsplit = 1)
            if parts[0]:
                result.append(TextNode(parts[0], node.text_type, node.url))
            result.append(TextNode(tup[0], TextType.LINK_TEXT, tup[1]))
            text = parts[1]
        if text:
            result.append(TextNode(text, node.text_type, node.url))
    return result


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

def text_to_textnode(text: str) -> list[TextNode]:
    text_node = [TextNode(text, TextType.PLAIN_TEXT)]
    bold_node = split_nodes_delimiter(text_node, "**", TextType.BOLD_TEXT)
    italic_node = split_nodes_delimiter(bold_node, "_", TextType.ITALIC_TEXT)
    code_node = split_nodes_delimiter(italic_node, "`", TextType.CODE_TEXT)
    link_node = split_nodes_link(code_node)
    image_node = split_nodes_image(link_node)
    return image_node

def markdown_to_blocks(markdown: str) -> list[str]:
    result = []
    split_str = markdown.split("\n\n")
    for string in split_str:
        if string:
            result.append(string.strip())
    return result

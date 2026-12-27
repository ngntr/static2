#!/usr/bin/env python3
import re
from textnode import TextNode, TextType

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
            return old_nodes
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
            return old_nodes
        for tup in extract_link:
            parts = text.split(f"[{tup[0]}]({tup[1]})", maxsplit = 1)
            if parts[0]:
                result.append(TextNode(parts[0], node.text_type, node.url))
            result.append(TextNode(tup[0], TextType.LINK_TEXT, tup[1]))
            text = parts[1]
        if text:
            result.append(TextNode(text, node.text_type, node.url))
    return result



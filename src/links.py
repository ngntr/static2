#!/usr/bin/env python3
import re

def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    reg_image = r"\!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    result = re.findall(reg_image, text)
    return result

def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    reg_link = r"(?<!\!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    result = re.findall(reg_link, text)
    return result


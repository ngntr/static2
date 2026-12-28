#!/usr/bin/env python3
from enum import Enum
import re

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered list"
    ORDERED_LIST = "ordered list"

def block_to_block_type(block: str) -> BlockType:

    if re.match(r"#{1,6}", block):
        return BlockType.HEADING
    if block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE
    
    list_lines = block.splitlines()
    
    if all(re.match(r">", line) for line in list_lines):
        return BlockType.QUOTE
    elif all(re.match(r"- ", line) for line in list_lines):
        return BlockType.UNORDERED_LIST
    elif all(re.match(rf"{i}\. ", line) for i, line in enumerate(list_lines, 1)):
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH

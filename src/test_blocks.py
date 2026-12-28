#!/usr/bin/env python3
import unittest
from blocks import BlockType, block_to_block_type
from functions import markdown_to_blocks

class TestBlocks(unittest.TestCase):
    def test_func_1(self):
        Testtext = """
# This is a heading

Cloude Code is a LLM by the ai company anthropic. It uses the best in the biz.
Yeah it really does. This is **fun** and really good _it_ is supper.

```
This is code text
```

> Quote
> this is what you asked for
> rly

- milk
- Bread
- cheese         

1. first
2. secound
3. third
        """

        list_blocks = markdown_to_blocks(Testtext)
        result = list(map(lambda x: block_to_block_type(x), list_blocks))
        self.assertEqual(result, [BlockType.HEADING, BlockType.PARAGRAPH, BlockType.CODE, BlockType.QUOTE, BlockType.UNORDERED_LIST, BlockType.ORDERED_LIST])

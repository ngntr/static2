#!/usr/bin/env python3

class HTMLNode:
    def __init__(self, tag: str = None, value: str = None, children: list[HTMLNode] = None, props: dict[str, str] = None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("This method is not implemented")

    def props_to_html(self) -> str:
        result = ""
        if self.props:
            for key in self.props:
                result += f' {key}="{self.props[key]}"'
            return result
        else:
            return ""

    def __repr__(self) -> str:
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"

class LeafNode(HTMLNode): 
    def __init__(self, tag: str, value: str, props: dict[str, str] = None) -> None:
        super().__init__(tag = tag, value = value, props = props)

    def to_html(self) -> str | ValueError:
        if not self.value:
            raise ValueError("This LeafNode has no <value> value!")
        
        if not self.tag:
            return self.value

        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        return f"LeafNode({self.tag}, {self.value}, {self.props})"

class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list[HTMLNode], props: dict[str, str] = None) -> None:
        super().__init__(tag = tag, children = children, props = props)

    def to_html(self) -> str | ValueError:
        if not self.tag:
            raise ValueError("This Parent has no <tag> value!")
        if not self.children:
            raise ValueError("This Parent has no <children> value!")

        result = ""
        for node in self.children:
            result += node.to_html()

        return f"<{self.tag}{self.props_to_html()}>{result}</{self.tag}>"















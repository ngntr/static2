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
                result += f"{key}={self.props[key]} "
            return result[:-1]
        else:
            return ""

    def __repr__(self) -> str:
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"



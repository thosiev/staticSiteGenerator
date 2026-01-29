import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
    def test_n_eq(self):
        node1 = TextNode("This is a text node", TextType.BOLD,"www.google.com")
        node2 = TextNode("This is a  node", TextType.BOLD,"www.google.com")
        self.assertNotEqual(node1, node2)
    def test_n_none(self):
        node1 = TextNode("This is a text node", TextType.BOLD,None)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node1, node2)
    def test_n_text(self):
        node1 = TextNode("This is a text node", TextType.LINK,None)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node1, node2)

if __name__ == "__main__":
    unittest.main()
from weight import sizes
import unittest


class Weigh(unittest.TestCase):
    def test_utf8(self):
        book = {
            "nbformat": 4,
            "cells": [{}, {"outputs": ["a"]}, {"outputs": ["é"]}, {"outputs": ["b"]}],
        }
        self.assertEqual(sizes(book), [(6, 3, 1), (5, 2, 1), (5, 4, 1)])

    def test_malformed(self):
        self.assertRaises(ValueError, sizes, {"nbformat": 3})
        self.assertRaises(
            ValueError, sizes, {"nbformat": 4, "cells": [{"outputs": 42}]}
        )

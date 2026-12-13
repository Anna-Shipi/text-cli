import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from textcli.factories import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
    create_pipeline
)

class TestFactories(unittest.TestCase):

    def test_replacer(self):
        replace = create_replacer('кот', 'пес')
        self.assertEqual( replace('кот и кот'), 'пес и пес')

    def test_prefix(self):
        prefix = create_prefix_adder('>> ')
        self.assertEqual( prefix('a\nb'), '>> a\n>> b')

    def test_word_filter(self):
        filter = create_word_filter(4)
        self.assertEqual( filter('кот пес мышка репка'), 'мышка репка')

    def test_pipeline(self):
        pipe = create_pipeline([create_replacer('кот', 'тигр'),
                                create_word_filter(4)])
        self.assertEqual(pipe('мой кот спит'), 'тигр спит')



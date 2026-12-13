import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))


from textcli.factories import create_replacer
from textcli.pipeline import TextProcessor


class TestTextProcessor(unittest.TestCase):

    def test_process(self):
        processor = TextProcessor([create_replacer('a','b')])
        self.assertEqual(processor.process('aaa'), 'bbb')

    def test_len(self):
        processor = TextProcessor([create_replacer('a','b')])
        self.assertEqual(len(processor), 1)
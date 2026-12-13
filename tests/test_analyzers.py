import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from textcli.analyzers import AnalizText
from textcli.factories import create_replacer


class TestAnalizText(unittest.TestCase):

    def test_call_and_history(self):
        analiz = AnalizText('привет мир')
        analiz(create_replacer('мир','котики!'))
        self.assertEqual(str(analiz), 'привет котики!')
        self.assertEqual(analiz.history(), ['replacer'])

    def test_len(self):
        analiz = AnalizText('котэ')
        self.assertEqual(len(analiz), 4)
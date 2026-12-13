import unittest

from textcli.decorators import count_calls, log_calls, retry
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))


class TestDecorators(unittest.TestCase):

    def test_count_calls(self):
        @count_calls
        def echo(text):
            return text

        echo('a')
        echo('b')
        self.assertEqual(echo.call_count, 2)

    def test_log_calls(self):
        @log_calls
        def upper(text):
            return text.upper()

        self.assertEqual(upper('abc'), 'ABC')

    def test_retry(self):
        @retry(times = 2)
        def ok():
            return 'ok'

        self.assertEqual(ok(),'ok')
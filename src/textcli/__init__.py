'''text-cli - пакет для обработки и анализа текстовых данных'''

__version__ = '1.0.0'

from .analyzers import AnalizText
from .pipeline import TextProcessor

__all__ = [
    "AnalizText",
    "TextProcessor",
    "__version__"
]
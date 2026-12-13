'''Фабрики-замыкания для преобразования текста'''

from .transformers import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
    create_pipeline
)

__all__ = [
    "create_replacer",
    "create_prefix_adder",
    "create_word_filter",
    "create_pipeline"
]
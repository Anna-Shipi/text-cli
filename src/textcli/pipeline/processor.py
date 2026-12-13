'''Класс-конвейер для последовательной обработки текста'''

class TextProcessor:
    '''Последовательно применяет набор текстовых преобразователей'''

    def __init__(self, transformers):
        '''Инициализирует конвейер списком функций-преобразователей'''
        self.transformers = transformers

    def process(self, text):
        '''Прогоняет текст через все преобразователи по очереди и возвращает результат'''
        for transformers in self.transformers:
            text = transformers(text)
            print("Имя преобразователя: " , transformers.__name__ , "промежуток: ", text)
        return text

    def __len__(self):
        '''Возвращает количество преобразователей в конвейере'''
        return len(self.transformers)

    def __iter__(self):
        '''Возвращает итератор по преобразователям конвейера'''
        return iter(self.transformers)

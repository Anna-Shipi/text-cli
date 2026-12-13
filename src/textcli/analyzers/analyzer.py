'''Класс-анализатор текста с сохранением истории операций'''
class AnalizText:
    '''Хранит текст, применяет к нему преобразователи и ведет историю вызовов'''

    def __init__(self, text):
        '''Инициализирует анализатор исходным текстом'''
        self._data = text
        self._history = []

    def __call__(self, transformer):
        '''Применяет преобразователь к тексту и записывает его имя в историю'''
        self._data = transformer(self._data)
        self._history.append(transformer.__name__)

    def __len__(self):
        '''Возвращает текущую длину текста в символах'''
        return len(self._data)

    def __str__(self):
        '''Возвращает первые 50 символов текущего текста'''
        return self._data[:50]

    def history(self):
        '''Возвращает список имен примененных преобразователем'''
        return self._history

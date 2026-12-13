'''Фабрики-замыкания для преобразования текста'''

def create_replacer(old, new):
    '''Замена фрагментов текста'''
    def replacer(text):
        return text.replace(old , new)
    return replacer

def create_prefix_adder(prefix):
    '''Добавление префикса к тексту'''
    def prefix_adder(text):
        lines = text.splitlines()
        new_lines = []
        for line in lines:
            new_lines.append(prefix + line)
        return '\n'.join(new_lines)
    return prefix_adder

def create_word_filter(min_length):
    '''Фильтрация слов по минимальной длине'''
    def word_filter(text):
        new_text = []
        words = text.split()

        for word in words:
            if len(word) >= min_length:
                new_text.append(word)
        return ' '.join(new_text)
    return word_filter

def create_pipeline(funcs):
    '''Объединение списков текстовых преобразователей в единый'''
    def pipeline(text):
        for func in funcs:
            text = func(text)
        return text
    return pipeline
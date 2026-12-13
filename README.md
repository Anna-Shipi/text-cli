# text-cli

Консольная утилита (CLI) для пакетной обработки, фильтрации и анализа текстовых файлов.  
Репозиторий: https://github.com/Anna-Shipi/text-cli.git

## Вариант и предметная область
- **Вариант ЛР № 8:** Closure_1
- **Предметная область:** обработка и анализ текстовых данных (`str`).

## Формат входных данных
Для хранения входных данных выбран формат `.txt`, так как программа работает с плоским текстом (`str`) без вложенных структур.

## Структура проекта 
- text-cli/
    - README.md
    - LICENSE
    - requirements.txt
    - .gitignore
    - main.py
    - data/
      -  input.txt
    - examples/
      - demo_usage.sh
    - src/
      - textcli/
        -  __init__.py
        - factories/
        - decorators/
        - analyzers/
        - pipeline/
    - tests/
      - __init__.py
      - test_factories.py
      - test_decorators.py
      - test_analyzers.py
      - test_pipeline.py

## Установка и требования к Python
- Python 3.10 или выше
- Внешние библиотеки не требуются (только стандартная библиотека)
- git clone [https://github.com/](https://github.com/Anna-Shipi/text-cli.git
cd text-cli
## Примеры запуска

### 1. Справка по всем аргументам
>python main.py --help

### 2. Режим process: фильтрация слов и добавление префикса с подробным выводом
>python main.py -i data/input.txt -o data/output.txt --mode process --min-length 4 --prefix "> " -v

### 3. Режим analyze: замена подстроки с выводом истории операций
>python main.py -i data/input.txt --mode analyze --replace мир Python

### 4. Режим stats: сводная статистика по тексту (символы, строки, слова, уникальные слова)
>python main.py -i data/input.txt --mode stats

##  Формат входного файла
Пример содержимого `data/input.txt`:
```text
Привет мир!
Это тестовый файл для работы
Кот мило спит на диване, а я занимаюсь
```

## Таблица аргументов CLI
| Аргументы | Коротко | Тип       | Обязательно | По умолчанию    | Описание                               |
|-----------|---------|-----------|-------------|-----------------|----------------------------------------|
| --input   | -i      | str       | Да          | -               | Путь к входному файлу .txt             |
| --output  | -o      | str       | Нет         | data/output.txt | Путь к выходному файлу                 |
| --mode   | -m      | str       | Нет         | process         | Режим: process, analyze, stats         |
| --verbose | -v      | флаг      | Нет         | False           | Подробный вывод шагов через @log_calls |
|--replace| -       | str & str | Нет         | None            | Заменить подстроку old на new          |
| --prefix| -       | str       | Нет         | None            | Добавить префикс в начало каждой строки |
|--min-length| -       | int       | Нет         | None            | Оставить слова длиной не менее указанной|



##  Как запустить тесты
>python -m unittest discover tests -v 

## Работу выполняла 
**Шипицына Анна ИТ-3,4**


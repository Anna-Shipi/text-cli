# text-cli

Консольная утилита (CLI) для пакетной обработки, фильтрации и анализа текстовых файлов.  
Репозиторий: https://github.com/Anna-Shipi/text-cli.git

## Вариант и предметная область
- **Вариант ЛР № 8:** Closure_1
- **Предметная область:** текстовые данные (`str`).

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
- ```bash 
  git clone [https://github.com/Anna-Shipi/text-cli.git](https://github.com/Anna-Shipi/text-cli.git)
  cd text-cli
  ```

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

## Отчёт по лабораторной работе

### История коммитов (`git log --graph --oneline --all`)
```text
* 0ee1817 (HEAD -> main) docs: add README with usage examples and CLI reference
*   f1baabe merge: integrate CLI interface
|\
| * a8a22f1 (feature/cli) chore: add sample input data
| * 01fb378 feat: add CLI interface with argparse, file IO and logging
|/
*   2c22085 merge: integrate modular package and tests
|\
| * 6574598 (feature/refactoring) test: add smoke tests for factories and pipeline
| * 48a4c73 refactor: split LR8 code into modular textcli package
|/
* 4b8bd5b chore: initialize project with gitignore, license and requirements
```

### Результаты тестирования (`python -m unittest discover tests -v`)
```text
test_call_and_history (test_analyzers.TestAnalizText.test_call_and_history) ... ok
test_len (test_analyzers.TestAnalizText.test_len) ... ok
test_count_calls (test_decorators.TestDecorators.test_count_calls) ... ok
test_log_calls (test_decorators.TestDecorators.test_log_calls) ... Функция upper
Аргументы ('abc',)
Результат ABC
ok
test_retry (test_decorators.TestDecorators.test_retry) ... ok
test_pipeline (test_factories.TestFactories.test_pipeline) ... ok
test_prefix (test_factories.TestFactories.test_prefix) ... ok
test_replacer (test_factories.TestFactories.test_replacer) ... ok
test_word_filter (test_factories.TestFactories.test_word_filter) ... ok
test_len (test_pipeline.TestTextProcessor.test_len) ... ok
test_process (test_pipeline.TestTextProcessor.test_process) ... Имя преобразователя:  replacer промежуток:  bbb
ok

----------------------------------------------------------------------
Ran 11 tests in 0.001s

OK

```

### Проверка негативных сценариев и кодов выхода
```text
1. Успешный запуск (код 0)
(PythonProject1) PS C:\...\text-cli> python main.py -i data/input.txt -o data/output.txt --min-length 4
Имя преобразователя:  word_filter промежуток:  Привет мир! тестовый файл работы мило спит диване, занимаюсь
Результат сохранён в data\output.txt
(PythonProject1) PS C:\...\text-cli> echo "Код выхода: $LASTEXITCODE"
Код выхода: 0

2. Файл не существует (код 1)
(PythonProject1) PS C:\...\text-cli> python main.py -i data/missing.txt
Ошибка чтения: {err}
(PythonProject1) PS C:\...\text-cli> echo "Код выхода: $LASTEXITCODE"
Код выхода: 1

3. Указана папка вместо файла (код 1)
(PythonProject1) PS C:\...\text-cli> python main.py -i data/
Ошибка чтения: {err}
(PythonProject1) PS C:\...\text-cli> echo "Код выхода: $LASTEXITCODE"
Код выхода: 1

4. Пустой файл (код 0 + предупреждение)
(PythonProject1) PS C:\...\text-cli> "" | Out-File -Encoding utf8 data/empty.txt
(PythonProject1) PS C:\...\text-cli> python main.py -i data/empty.txt

Предупреждение: фильтры не заданы, возвращаю исходный текст
Результат сохранён в data\output.txt
(PythonProject1) PS C:\...\text-cli> echo "Код выхода: $LASTEXITCODE"

Код выхода: 0

5. Битый формат / не UTF-8 (код 3)
(PythonProject1) PS C:\...\text-cli> [System.IO.File]::WriteAllBytes("data/broken.txt", [byte[]](0xFF, 0xFE, 0x00, 0x80))
(PythonProject1) PS C:\...\text-cli> python main.py -i data/broken.txt
Ощибка формата: Неверный формат или кодировка файла (ожидается UTF-8): data/broken.txt
(PythonProject1) PS C:\...\text-cli> echo "Код выхода: $LASTEXITCODE"

Код выхода: 3

6. Нет прав на запись (код 2)
(PythonProject1) PS C:\...\text-cli> python main.py -i data/input.txt -o C:\Windows\System32\out.txt
Предупреждение: фильтры не заданы, возвращаю исходный текст
Ошибка записи в C:\Windows\System32\out.txt: [Errno 13] Permission denied: 'C:\\Windows\\System32\\out.txt'
(PythonProject1) PS C:\...\text-cli> echo "Код выхода: $LASTEXITCODE"

Код выхода: 2
```

### Пример журнала работы (`data/app.log`)
```text
[2026-12-13 22:09:41] [INFO] Запуск textcli версии 1.0.0
[2026-12-13 22:09:41] [INFO] Аргументы запуска: {'output': 'data/output.txt', 'input': 'data/input.txt', 'mode': 'process', 'verbose': False, 'replace': None, 'prefix': None, 'min_length': 4}
[2026-12-13 22:09:41] [INFO] Загружен файл: data\input.txt (79 символов)
[2026-12-13 22:09:41] [INFO] Результат сохранен в файл: data\output.txt (60 символов)
[2026-12-13 22:09:41] [INFO] Работа утилиты успешно завершена
[2026-12-13 22:11:48] [INFO] Запуск textcli версии 1.0.0
[2026-12-13 22:11:48] [INFO] Аргументы запуска: {'output': 'data/output.txt', 'input': 'data/missing.txt', 'mode': 'process', 'verbose': False, 'replace': None, 'prefix': None, 'min_length': None}
[2026-12-13 22:11:48] [ERROR] Ошибка чтения: Файл не найден: data\missing.txt

```
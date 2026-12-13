import argparse
import sys
from pathlib import Path
from datetime import datetime


sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from textcli import __version__
from textcli.analyzers import AnalizText
from textcli.decorators import log_calls
from textcli.factories import (create_prefix_adder, create_replacer, create_word_filter)
from textcli.pipeline import TextProcessor

log_path = Path('data/app.log')

def write_log(level , message):
    '''Дописывает время и уровень в журнал'''
    log_path.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    line = f"[{timestamp}] [{level}] {message}\n"
    with log_path.open('a', encoding='utf-8') as log_file:
        log_file.write(line)


def load_data(path):
    '''Чтение текста из файла с проверками(существование, тип, пустота)'''
    if not path.exists():
        raise FileNotFoundError(f'Файл не найден: {path}')
    if path.is_dir():
        raise IsADirectoryError(f'Указана папка , не файл: {path}')


    text = path.read_text(encoding='utf-8')
    if not text.strip():
        print(f'Файл {path} пустой')
        write_log('WARNING', f'Загружен пустой файл: {path}')
    else:
        write_log('INFO', f'Загружен файл: {path} ({len(text)} символов)')
    return text


def save_data(path , text):
    '''Создание директории при необходимости, и сохранение текста в файл'''
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    write_log('INFO',f'Результат сохранен в файл: {path} ({len(text)} символов)' )


def parse_args():
    '''Разбирает аргументы командной строки'''
    parser = argparse.ArgumentParser(description='CLI-утилита для обработки и анализа текста')

    parser.add_argument(
        '-o', '--output',
        type=str,
        default='data/output.txt',
        help='Путь к выходному файлу',
    )
    parser.add_argument(
        '-i', '--input',
        type=str,
        required=True,
        help='Путь к входному файлу',
    )
    parser.add_argument(
        '-m', '--mode',
        type=str,
        choices=['process', 'analyze', 'stats'],
        default='process',
        help='Режим работы: process, analyze или stats',
    )
    parser.add_argument(
        '-v','--verbose',
        action='store_true',
        help='Подробный вывод шагов обработки',
    )

    parser.add_argument(
        '--replace',
        nargs=2,
        metavar=('old','new'),
        type=str,
        default=None,
        help='Заменить old на new (два аргумента)',
    )
    parser.add_argument(
        '--prefix',
        type=str,
        default=None,
        help='Добавить указанный префикс в начало каждой строки',
    )
    parser.add_argument(
        '--min-length',
        type=int,
        default=None,
        help='Оставить в тексте только слова длиной не менее указанной',
    )
    return parser.parse_args()


def build_filters(args):
    '''Собирает список фильтров по аргументам CLI'''
    filters = []

    if args.replace is not None:
        filters.append(create_replacer(args.replace[0], args.replace[1]))

    if args.prefix is not None:
        filters.append(create_prefix_adder(args.prefix))

    if args.min_length is not None:
        filters.append(create_word_filter(args.min_length))

    if args.verbose:
        wrapped = []
        for f in filters:
            wrapped.append(log_calls(f))
        filters = wrapped

    return filters


def mode_process(text, args):
    '''прогоняет текст через TextProcessor'''
    filters = build_filters(args)
    if not filters:
        print('Предупреждение: фильтры не заданы, возвращаю исходный текст')
        return text

    return TextProcessor(filters).process(text)


def mode_analyze(text, args):
    '''применяет фильтры через AnalizText и выводит историю'''
    filters = build_filters(args)
    analyzer = AnalizText(text)

    if not filters:
        print('Предупреждение: фильтры не заданы - история операций пуста')
    else:
        for f in filters:
            analyzer(f)

    print('Результат: ',str(analyzer))
    print('Длина текста: ',len(analyzer))
    print('История операций: ',analyzer.history())


def mode_stats(text):
    '''вывод сводной статистики по тексту.'''
    analyzer = AnalizText(text)
    print('Символов: ',len(analyzer))
    print('Строк: ',len(text.splitlines()))
    print('Слова: ',len(text.split()))
    print('Уникальных слов: ',len(set(text.lower().split())))


def main():
    '''Основная функция запуска CLI-утилиты'''
    write_log('INFO', f'Запуск textcli версии {__version__}')
    args = parse_args()
    write_log("INFO", f"Аргументы запуска: {vars(args)}")

    try:
        text = load_data(Path(args.input))
    except (FileNotFoundError, IsADirectoryError, PermissionError) as err:
        print('Ошибка чтения: {err}')
        write_log('ERROR', f'Ошибка чтения: {err}')
        return 1
    except UnicodeDecodeError:
        msg = f'Неверный формат или кодировка файла (ожидается UTF-8): {args.input}'
        print(f'Ощибка формата: {msg}')
        write_log('ERROR', msg)
        return 3

    if args.mode == 'process':
        res = mode_process(text, args)
        output_path = Path(args.output)
        try:
            save_data(output_path, res)
        except (PermissionError, OSError) as err:
            print(f'Ошибка записи в {output_path}: {err}')
            write_log('ERROR' , f'ошибка записи в {output_path}: {err}')
            return 2
        print(f"Результат сохранён в {output_path}")
    elif args.mode == 'analyze':
        mode_analyze(text, args)
    elif args.mode == 'stats':
        mode_stats(text)

    write_log('INFO' , 'Работа утилиты успешно завершена')
    return 0

if __name__ == '__main__':
    sys.exit(main())
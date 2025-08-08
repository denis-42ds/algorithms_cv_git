# Необходимо, учитывая строку, заменить каждую букву ее позицией в алфавите.
# Если что-то в тексте не является буквой, игнорируйте это и не возвращайте.
# «a» = 1, «b» = 2 и т.д.
#
# Пример:
# alphabet_position("The sunset sets at twelve o' clock.")
# Должен вернуть "20 8 5 19 21 14 19 5 20 19 5 20 19 1 20 20 23 5 12 22 5 15 3 12 15 3 11" (в виде строки)

#def alphabet_position(text: str) -> str:
#  return ""

# Импорт модуля string, чтобы получить доступ к строке с буквами нижнего регистра
import string

def alphabet_position(text: str) -> str:
    # Словарь для быстрого поиска позиции буквы
    alphabet_dict = {
        char: i for i, char in enumerate(string.ascii_lowercase, 1)
    }

    # Список для хранения позиций
    positions = []

    # Перевод строки в нижний регистр, чтобы упростить поиск
    for char in text.lower():
        # Проверка символа
        if char in alphabet_dict:
            # Добавление позиции буквы в список
            positions.append(str(alphabet_dict[char]))

    # Объединение всех позиций в одну строку, разделяя их пробелами
    return " ".join(positions)

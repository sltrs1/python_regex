from pprint import pprint
import csv
import re
from collections import defaultdict

# Регулярное выражение для разбора телефонного номера
pattern = re.compile(r"""
^(?:\+7|8) # код страны
\D*        # мусорные символы типа скобок, минусов и точек 
(\d{3})    # код города
\D* 
(\d{3})    # блок из 3 цифр
\D* 
(\d{2})    # 1-й блок из 2 цифр
\D*
(\d{2})    # 2-й блок из 2 цифр
(?:\D*доб\.?\s*(\d+))? # добавочный код, если есть
""", re.VERBOSE)


def normalize(phone):
    """
    Функция приведения номера к требуемому формату +7(999)999-99-99 доб.9999
    :param phone: строка, содержащая номер телефона в произвольном формате
    :return: строка с номером в требуемом формате
    """
    match = pattern.search(phone)
    if not match:
        return None

    city, p1, p2, p3, ext = match.groups()

    base = f"+7({city}){p1}-{p2}-{p3}"

    if ext:
        return f"{base} доб.{ext}"
    return base


def merge_records(rec1, rec2):
    """
    Функция объединения двух записей
    :param rec1: первая запись
    :param rec2: вторая запись
    :return: результат объединения
    """
    merged = []
    for val1, val2 in zip(rec1, rec2):
        if val1 and val2:
            merged.append(val1)
        else:
            merged.append(val1 or val2)
    return merged


if __name__ == '__main__':
    with open("phonebook_raw.csv", newline="", encoding="utf-8") as f:
        rows = csv.reader(f, delimiter=",")
        contacts_list = list(rows)

    # Задание 1 - разнести ФИО на правильные позиции.
    for row in contacts_list[1:]:
        fio = ((" ".join(row[0:3])).strip()).split()

        for i in range(len(fio)):
            row[i] = fio[i]

    # Задание 2 - привести телефоны к единому стилю
    for row in contacts_list[1:]:
        row[5] = normalize(row[5])

    # Задание 3 - объединить дубликаты
    header = contacts_list[0]
    merged_dict = defaultdict(lambda: [''] * len(header))
    for row in contacts_list[1:]:
        key = (row[0], row[1])  # lastname, firstname
        merged_dict[key] = merge_records(merged_dict[key], row)

    new_contacts_list = [header]
    for key, value in merged_dict.items():
        new_contacts_list.append(value)

    # код для записи файла в формате CSV
    with open("phonebook.csv", "w", newline="", encoding="utf-8") as f:
        datawriter = csv.writer(f, delimiter=',')
        datawriter.writerows(new_contacts_list)

    pass

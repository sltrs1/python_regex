from pprint import pprint
import csv





if __name__ == '__main__':
    with open("phonebook_raw.csv", newline="", encoding="utf-8") as f:
        rows = csv.reader(f, delimiter=",")
        contacts_list = list(rows)
    pprint(contacts_list)

    # код для записи файла в формате CSV
    with open("phonebook.csv", "w", newline="", encoding="utf-8") as f:
        datawriter = csv.writer(f, delimiter=',')
        # Вместо contacts_list подставьте свой список
        datawriter.writerows(contacts_list)






    pass
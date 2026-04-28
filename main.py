from pprint import pprint
import csv
import re

# Читаем адресную книгу в формате CSV в список contacts_list
with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)
pprint(contacts_list)

# 1. Привести ФИО к единому виду (разделить на три поля)
# 2. Привести номер телефона к формату +7(999)999-99-99 доб.9999
# 3. Объединить дублирующиеся записи о человеке

def normalize_name(row):
    lastname, firstname, surname = '', '', ''
    full_name = ' '.join(row[:3]).strip().split()
    if len(full_name) > 0: lastname = full_name[0]
    if len(full_name) > 1: firstname = full_name[1]
    if len(full_name) > 2: surname = full_name[2]
    return [lastname, firstname, surname] + row[3:]

def normalize_phone(phone):
    if not phone:
        return ''
    match = re.match(r'(?:\+7|8)?[\s\-\(]*(\d{3})[\s\-\)]*(\d{3})[\s\-\)]*(\d{2})[\s\-\)]*(\d{2})', phone)
    dob_match = re.search(r'доб\.?\s*(\d+)', phone, re.IGNORECASE)
    if match:
        a, b, c, d = match.groups()
        formatted = f"+7({a}){b}-{c}-{d}"
        if dob_match:
            formatted += f" доб.{dob_match.group(1)}"
        return formatted
    return phone

header = contacts_list[0]
contacts_dict = {}

for row in contacts_list[1:]:
    row = normalize_name(row)
    row[5] = normalize_phone(row[5])
    key = (row[0].lower(), row[1].lower())

    if key in contacts_dict:
        existing = contacts_dict[key]
        for i in range(len(existing)):
            if not existing[i]:
                existing[i] = row[i]
    else:
        contacts_dict[key] = row

contacts = [header] + list(contacts_dict.values())

# Код для записи файла в формате CSV
with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(contacts)

print("Результат сохранён в phonebook.csv")
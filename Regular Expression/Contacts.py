import re
#from pprint import pprint
import csv


with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

# pprint(contacts_list)

# TODO 1: выполнить пункты 1-3 ДЗ
# ваш код
for i in range(len(contacts_list)):
    contact = contacts_list[i]
    full_name = " ".join(contact[:3])
    parts = full_name.split()
    if len(parts) == 3:
        contacts_list[i][0] = parts[0]
        contacts_list[i][1] = parts[1]
        contacts_list[i][2] = parts[2]
    elif len(parts) == 2:
        contacts_list[i][0] = parts[0]
        contacts_list[i][1] = parts[1]
        contacts_list[i][2] = ''
    elif len(parts) == 1:
        contacts_list[i][0] = parts[0]
        contacts_list[i][1] = ''
        contacts_list[i][2] = ''


for i in range(len(contacts_list)):
    if i == 0:
        continue
    contact = contacts_list[i]
    if not contact[5]:
        continue
    pattern_ext = r'(доб|ext)\.?\s*(\d+)'
    match = re.search(pattern_ext, contact[5])

    if match:
        extra = match.group(2)
        clean_phone = re.sub(pattern_ext, '', contact[5])
    else:
        extra = ''
        clean_phone = contact[5]
    phone = re.sub(r"\D", '', clean_phone)

    if len(phone) == 11 and phone[0] == '8':
        phone = '7' + phone[1:]
    elif len(phone) == 10:
        phone = '7' + phone
    elif len(phone) == 11 and phone[0] == '7':
        phone = phone
    else:
        continue

    formatted = f'+7({phone[1:4]})-{phone[4:7]}-{phone[7:9]}-{phone[9:11]}'

    if extra:
        formatted += f' доб.{extra}'

    contacts_list[i][5] = formatted


dupl_dict = {}
for contact in contacts_list:
    lastname = contact[0]
    firstname = contact[1]
    keys = (lastname, firstname)

    if keys not in dupl_dict.keys():
        dupl_dict[keys] = contact
    else:
        old = dupl_dict[keys]
        for i in range(len(contact)):
            if not old[i] and contact[i]:
                old[i] = contact[i]
contacts_list = (dupl_dict.values())

# TODO 2: сохраните получившиеся данные в другой файл
# код для записи в формате CSV
with open('phonebook.csv', 'w', encoding='utf-8', newline='') as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(contacts_list)


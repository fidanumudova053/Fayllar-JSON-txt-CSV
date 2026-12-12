import json
import os
FILE_NAME = "contacts.json"
def load_contacts():
    if not os.path.exists(FILE_NAME):
        return {}
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        print("Fayl korlanıb, boş siyahı ilə başlanır.")
        return {}
def save_contacts(contacts):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(contacts, file, ensure_ascii=False, indent=2)
def show_contacts(contacts):
    if not contacts:
        print("Kontakt yoxdur.")
    else:
        for name, phone in contacts.items():
            print(name, ":", phone)
def add_contact(contacts):
    name = input("Adı daxil edin: ")
    phone = input("Telefon nömrəsini daxil edin: ")
    contacts[name] = phone
    save_contacts(contacts)
    print("Kontakt əlavə edildi.")
def delete_contact(contacts):
    name = input("Silinəcək kontaktın adını daxil edin: ")
    if name in contacts:
        del contacts[name]
        save_contacts(contacts)
        print("Kontakt silindi.")
    else:
        print("Kontakt tapılmadı.")


def search_contact(contacts):
    name = input("Axtarılan adı daxil edin: ")

    if name in contacts:
        print(name, ":", contacts[name])
    else:
        print("Kontakt tapılmadı.")


contacts = load_contacts()

while True:
    print("\n1. Kontaktları göstər")
    print("2. Kontakt əlavə et")
    print("3. Kontakt sil")
    print("4. Kontakt axtar")
    print("5. Çıxış")

    choice = input("Seçiminizi daxil edin: ")

    if choice == "1":
        show_contacts(contacts)

    elif choice == "2":
        add_contact(contacts)

    elif choice == "3":
        delete_contact(contacts)

    elif choice == "4":
        search_contact(contacts)

    elif choice == "5":
        print("Proqram bağlandı.")
        break

    else:
        print("Yanlış seçim!")
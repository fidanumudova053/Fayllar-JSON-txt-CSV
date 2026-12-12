from datetime import datetime
filename = "diary.txt"
while True:
    print("1. Yeni qeyd")
    print("2. Bütün qeydləri göstər")
    print("3. Sözə görə axtar")
    print("4. Çixiş")
    choice = input("Seçiminizi daxil edin: ")
    if choice == "1":
        note = input("Bu gün nə etdiniz? ")
        now = datetime.now()
        date_time = now.strftime("%d.%m.%Y %H:%M")
        with open(filename, "a", encoding="utf-8") as file:
            file.write(f"[{date_time}] {note}\n")
        print("Qeyd uğurla əlavə edildi!")
    elif choice == "2":
        try:
            with open(filename, "r", encoding="utf-8") as file:
                content = file.read()
            if content:
                print("\n--- BÜTÜN QEYDLƏR ---")
                print(content)
            else:
                print("Hələ qeyd yoxdur.")
        except FileNotFoundError:
            print("Hələ qeyd yoxdur.")
    elif choice == "3":
        word = input("Axtarilacaq sözü daxil edin: ")
        try:
            with open(filename, "r", encoding="utf-8") as file:
                found = False
                for line in file:
                    if word.lower() in line.lower():
                        print(line, end="")
                        found = True
                if not found:
                    print("Bu sözə uyğun qeyd tapılmadı.")
        except FileNotFoundError:
            print("Hələ qeyd yoxdur.")
    elif choice == "4":
        print("Proqramdan çıxılır...")
        break
    else:
        print("Yanlış seçim! Yenidən cəhd edin.")
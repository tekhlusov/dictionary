phonebook = []

while True:
    command = input("Введіть команду (add/delete/search/show/exit): ")
    if command == "exit":
        break
    elif command == "add":
        name = input("Введіть ім'я: ")
        phone = input("Введіть номер телефону: ")
        phonebook.append({"name": name,"phone": phone})
    elif command == "delete":
        id = int(input("Введіть ID користувача: "))
        phonebook.pop(id)
    elif command == "search":
        name = input("Введіть шуканого користувача: ")
        for user in phonebook:
            if user["name"] == name:
                print(f"Користувач {user['name']} - {user['phone']}")
                break
        else:
            print("User is not found")
    elif command == "show":
        for user in phonebook:
            print(f"{user['name']} - {user['phone']}")
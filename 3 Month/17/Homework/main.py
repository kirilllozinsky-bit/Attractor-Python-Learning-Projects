contacts = []

file = open("contacts.txt", "r+")
for line in file:
    if not line.strip():
        continue
    name, phone = line.strip().split(",")
    contacts.append({"name": name.strip(), "phone": phone.strip()})
file.close()

user_actions = {}

def search_contact(name):
    for contact in contacts:
        if contact["name"] == name:
            return contact
    return None

def show_all():
    print("\nName       Phone")
    for contact in sorted(contacts, key=lambda c: c["name"]):
        print(f"{contact['name']:<10} {contact['phone']}")
    print()

def add():
    name = input("Name: ")
    if "," in name or ";" in name:
        print("Name contains invalid characters.")
        return
    if search_contact(name):
        print("This contact already exists.")
        return
    phone = input("Enter phone number: ")
    contacts.append({"name": name.strip(), "phone": phone.strip()})

    file = open("contacts.txt", "w")
    for c in contacts:
        file.write(f"{c['name']},{c['phone']}\n")
    file.close()

    print("Added successfully.")

def find():
    name = input("Who are we searching for: ")
    contact = search_contact(name)
    if contact:
        print(f"{contact['name']} - {contact['phone']}")
    else:
        print("Contact not found.")

def edit():
    name = input("Contact name: ")
    contact = search_contact(name)
    if not contact:
        print("Contact not found.")
        return

    new_name = input(f"New name ({contact['name']}) > ").strip()
    if new_name and ("," in new_name or ";" in new_name):
        print("New name contains invalid characters.")
        return
    contact['name'] = new_name or contact['name']
    contact['phone'] = input(f"New number ({contact['phone']}) > ").strip() or contact['phone']

    file = open("contacts.txt", "w")
    for c in contacts:
        file.write(f"{c['name']},{c['phone']}\n")
    file.close()

    print("Contact updated.")

def delete():
    name = input("Contact for deletion: ")
    contact = search_contact(name)
    if not contact:
        print("Contact not found.")
        return
    if input(f"Delete {contact['name']}? (yes/no): ") in ["yes", "y"]:
        contacts.remove(contact)

        file = open("contacts.txt", "w")
        for c in contacts:
            file.write(f"{c['name']},{c['phone']}\n")
        file.close()

        print("Successfully deleted.")
    else:
        print("Deletion cancelled.")

def main():
    global user_actions
    user_actions = {
        "list": show_all,
        "add": add,
        "find": find,
        "edit": edit,
        "delete": delete
    }

    while True:
        command_request = input(
            "\nHello. Glad to see you - User"
            "\nYou can use commands: (list, add, find, edit, delete, exit)\n "
        )
        if command_request == "exit":
            print("Program is now exiting. Thanks for your choice")
            break
        action = user_actions.get(command_request)
        if action:
            action()
        else:
            print("Unknown command.")

if __name__ == "__main__":
    main()

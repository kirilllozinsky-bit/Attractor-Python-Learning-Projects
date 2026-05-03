contacts = [
    {"name": "John", "phone": "123456"},
    {"name": "Jane", "phone": "564321"},
    {"name": "Bob", "phone": "+1234"},
]

user_actions = {}

def search_contact(name):
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            return contact
    return None

def show_all():
    print("\nName       Phone")
    for contact in contacts:
        print(f"{contact['name']:<10} {contact['phone']}")
    print()

def add():
    name = input("Name: ")
    if search_contact(name):
        print("This contact already exist.")
        return
    phone = input("Enter phone number: ")
    contacts.append({"name": name, "phone": phone})
    print("Added successfully.")

def find():
    name = input("Who are we searching for: ")
    contact = search_contact(name)
    if contact:
        print(f"{contact['name']} - {contact['phone']}")
    else:
        print("Contact not founded.")

def edit():
    name = input("Contact name: ")
    contact = search_contact(name)
    if not contact:
        print("Contact not founded.")
        return
    contact['name'] = input(f"New name ({contact['name']}) > ") or contact['name']
    contact['phone'] = input(f"New number ({contact['phone']}) > ") or contact['phone']
    print("Contact refreshed.")

def delete():
    name = input("Contact for deletion: ")
    contact = search_contact(name)
    if not contact:
        print("Contact not founded.")
        return
    if input(f"Delete {contact['name']}? (yes/no): ").lower() in ["yes", "y"]:
        contacts.remove(contact)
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
        command_request = input("\nHello. Glad to see you - User"
                                "\nYou can use commands: (list, add, find, edit, delete, exit)\n ").lower()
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

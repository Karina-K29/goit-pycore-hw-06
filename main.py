
from address_book import AddressBook
from functions_handler import (
    parse_input,
    hello_handler,
    add_contact,
    change_contact,
    show_contact,
    show_all_contacts,
)


def main() -> None:
    book = AddressBook()
    print("Welcome to the assistant bot!")

    handlers = {
        "hello": hello_handler,
        "add": add_contact,
        "change": change_contact,
        "phone": show_contact,
        "all": show_all_contacts,
    }

    while True:
        user_input = input("Enter a command: ").strip()
        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print("Good bye!")
            break

        handler = handlers.get(command)
        if handler:
            print(handler(args, book))
        else:
            print("Invalid command")


if __name__ == "__main__":
    main()
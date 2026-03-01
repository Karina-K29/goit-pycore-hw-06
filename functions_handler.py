"""Command handlers for the assistant bot"""

from address_book import AddressBook, Record


def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except IndexError:
            return "Enter the required arguments for the command"
        except KeyError:
            return "Contact not found"
        except ValueError as e:
            return str(e)
        
    return inner


def parse_input(user_input: str) -> tuple[str, list[str]]:
    parts = user_input.split()
    if not parts:
        return "", []
    cmd, *args = parts
    return cmd.strip().lower(), args


@input_error
def hello_handler(args: list[str], book: AddressBook) -> str:
    return "How can I help you?"


@input_error
def add_contact(args: list[str], book: AddressBook) -> str:
    name, phone = args  # ValueError якщо не 2 аргумента
    record = Record(name)
    record.add_phone(phone)  # ValueError якщо номер тел не 10 цифр
    book.add_record(record)
    return "Contact added"


@input_error
def change_contact(args: list[str], book: AddressBook) -> str:
    name, phone = args
    record = book.find(name)  # KeyError немає контакту

    # логіка першої команди change: заміняємо перший тел або додаємо, якщо немає
    if record.phones:
        record.edit_phone(record.phones[0].value, phone)  # валідує новий
    else:
        record.add_phone(phone)

    return "Contact updated"


@input_error
def show_contact(args: list[str], book: AddressBook) -> str:
    name = args[0]
    record = book.find(name)
    if not record.phones:
        return "No phones for this contact"
    return "; ".join(p.value for p in record.phones)


@input_error
def show_all_contacts(args: list[str], book: AddressBook) -> str:
    """Show all contacts (args ignored)"""
    if not book.data:
        return "Contact book is empty"
    return "\n".join(str(record) for record in book.data.values())
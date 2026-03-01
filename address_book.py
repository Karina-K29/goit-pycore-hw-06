"""Address book models for the assistant bot"""

from collections import UserDict


class Field:
    def __init__(self, value: str):
        self.value = value.strip()

    def __str__(self) -> str:
        return self.value


class Name(Field):
    def __init__(self, value: str):
        super().__init__(value)
        if not self.value:
            raise ValueError("Name cannot be empty")


class Phone(Field):
    def __init__(self, value: str):
        super().__init__(value)
        if not (self.value.isdigit() and len(self.value) == 10):
            raise ValueError("Phone number must contain exactly 10 digits")


class Record:
    def __init__(self, name: str):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone: str) -> None:
        self.phones.append(Phone(phone))

    def find_phone(self, phone: str) -> Phone:
        phone = phone.strip()
        found = next((p for p in self.phones if p.value == phone), None)
        if not found:
            raise ValueError("Phone not found")
        return found

    def remove_phone(self, phone: str) -> None:
        self.phones.remove(self.find_phone(phone))  # ValueError якщо не знайдено

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        self.find_phone(old_phone).value = Phone(new_phone).value  # валідація new_phone

    def __str__(self) -> str:
        phones_str = "; ".join(p.value for p in self.phones)
        return f"Contact name: {self.name.value}, phones: {phones_str}"


class AddressBook(UserDict):
    def add_record(self, record: Record) -> None:
        self.data[record.name.value] = record

    def find(self, name: str) -> Record:
        name = name.strip()
        if name not in self.data:
            raise KeyError("Contact not found")
        return self.data[name]

    def delete(self, name: str) -> None:
        name = name.strip()
        if name not in self.data:
            raise KeyError("Contact not found")
        del self.data[name]
class phone_book:
    phone_directory = []
    count = 0

    def __init__(self, name, phone_no):
        self.name = name
        self.phone_no = phone_no
        phone_book.count += 1
        phone_book.phone_directory.append(self)

    def show_contact(self):
        return f"Name : {self.name}, Contact: {self.phone_no}"
    
    @classmethod
    def total_count(cls):
        print(f"Total contacts are {cls.count}")

    @classmethod
    def show_all_contact(cls):
        if len(cls.phone_directory) == 0:
            print("There is no contact in the phone directory")

        else:
            for contact in cls.phone_directory:
                print(contact.show_contact())

    @classmethod
    def contact_search(cls, search_name):
        for contact in cls.phone_directory:
            if contact.name.lower() == search_name.lower():
                print(f"Searched contact \nContact of {contact.name} is {contact.phone_no}")
                return

        print(f"No contact found for {search_name}")

    @staticmethod
    def valid_phone(number):
        if len(number) >= 8 and number.isdigit():
            return True
        else:
            return False

while True:
    work = input("what you want to start with: Add / Search / Show / Exit: ").strip().lower()

    if work == "add":
        no_contact = int(input("How many contacts do you want to add? "))
        
        for i in range(no_contact):
            name = input("Enter the name of the contact: ")
            phone_number = input("Enter the phone number: ")
            if phone_book.valid_phone(phone_number):
                phone_book(name, phone_number)
                print("Contact saved")
            else:
                print(f"Invalid number of {name}, contact not saved")

    elif work == "search":
        no_search = int(input("How many contacts do you want to search? "))

        for i in range(no_search):
            name = input("Enter the name to search: ")
            phone_book.contact_search(name)

    elif work == "show":
        phone_book.show_all_contact()
        phone_book.total_count()

    elif work == "exit":
        break

    else:
        print("Please enter Add, Search, Show or Exit")
from books import add_book, delete_book, search_book, update_book, view_books
from members import register_member
from transaction import issue_book, return_book


def display_menu():

    print("\n================================")
    print("     LIBRARY MANAGEMENT SYSTEM")
    print("================================")

    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Register Member")
    print("7. Issue Book")
    print("8. Return Book")
    print("9. Exit")


while True:

    display_menu()

    choice = input("Enter your choice: ")

    if choice.isdigit():
        choice = int(choice)
    else:
        print("Please enter a valid number!")
        continue

    if choice == 1:
         add_book()
       
    elif choice == 2:       
         view_books()

    elif choice == 3:      
       search_book()

    elif choice == 4:
         update_book()

    elif choice == 5:
        delete_book()

    elif choice == 6:
        register_member()

    elif choice == 7:
        issue_book()

    elif choice == 8:
        return_book()

    elif choice == 9:
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid Choice!")

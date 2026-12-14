from database import create_connection


def add_book():

    title = input("Enter book title: ")
    author = input("Enter author name: ")
    quantity = int(input("Enter quantity: "))

    connection = create_connection()
    cursor = connection.cursor()

    query = "INSERT INTO books (title, author, quantity) VALUES (%s, %s, %s)"

    values = (title, author, quantity)

    cursor.execute(query, values)

    connection.commit()

    print("Book added successfully!")

    cursor.close()
    connection.close()
    
    
def view_books():

    connection = create_connection()
    cursor = connection.cursor()

    query = "SELECT * FROM books"

    cursor.execute(query)

    books = cursor.fetchall()

    if books:
        print("\n========== BOOK LIST ==========")

        for book in books:
            print("Book ID:", book[0])
            print("Title:", book[1])
            print("Author:", book[2])
            print("Quantity:", book[3])
            print("------------------------------")

    else:
        print("No books found!")

    cursor.close()
    connection.close()



def search_book():

    title = input("Enter book title to search: ")

    connection = create_connection()
    cursor = connection.cursor()

    query = "SELECT * FROM books WHERE title = %s"

    values = (title,)

    cursor.execute(query, values)

    book = cursor.fetchone()

    if book:
        print("\nBook Found!")
        print("Book ID:", book[0])
        print("Title:", book[1])
        print("Author:", book[2])
        print("Quantity:", book[3])

    else:
        print("Book not found!")

    cursor.close()
    connection.close()



def update_book():

    book_id = int(input("Enter Book ID to update: "))
    new_quantity = int(input("Enter new quantity: "))

    connection = create_connection()
    cursor = connection.cursor()

    query = "UPDATE books SET quantity = %s WHERE book_id = %s"

    values = (new_quantity, book_id)

    cursor.execute(query, values)

    connection.commit()

    if cursor.rowcount > 0:
        print("Book quantity updated successfully!")
    else:
        print("Book ID not found!")

    cursor.close()
    connection.close()



def delete_book():

    book_id = int(input("Enter Book ID to delete: "))

    connection = create_connection()
    cursor = connection.cursor()

    query = "DELETE FROM books WHERE book_id = %s"

    values = (book_id,)

    cursor.execute(query, values)

    connection.commit()

    if cursor.rowcount > 0:
        print("Book deleted successfully!")
    else:
        print("Book ID not found!")

    cursor.close()
    connection.close()

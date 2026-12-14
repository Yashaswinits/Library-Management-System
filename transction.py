from database import create_connection


def issue_book():

    member_id = int(input("Enter Member ID: "))
    book_id = int(input("Enter Book ID: "))

    connection = None
    cursor = None

    try:
        connection = create_connection()
        cursor = connection.cursor()

        # Check member
        cursor.execute(
            "SELECT member_id FROM members WHERE member_id = %s",
            (member_id,)
        )

        member = cursor.fetchone()

        if not member:
            print("Member not found!")
            return

        # Check book
        cursor.execute(
            "SELECT quantity FROM books WHERE book_id = %s",
            (book_id,)
        )

        book = cursor.fetchone()

        if not book:
            print("Book not found!")
            return

        if book[0] <= 0:
            print("Book is currently unavailable!")
            return

        # Insert issue record
        query = """
        INSERT INTO issued_books
        (book_id, member_id, issue_date, status)
        VALUES (%s, %s, CURDATE(), 'Issued')
        """

        cursor.execute(query, (book_id, member_id))

        # Reduce quantity
        cursor.execute(
            "UPDATE books SET quantity = quantity - 1 WHERE book_id = %s",
            (book_id,)
        )

        connection.commit()

        print("Book issued successfully!")

    except Exception as e:  # noqa: BLE001
        if connection:
            connection.rollback()

        print("Database error:", e)

    finally:
        if cursor:
            cursor.close()

        if connection:
            connection.close()



def return_book():

    issue_id = int(input("Enter Issue ID: "))

    connection = create_connection()
    cursor = connection.cursor()

    # Check whether the issue exists
    query = """
    SELECT book_id, status
    FROM issued_books
    WHERE issue_id = %s
    """

    cursor.execute(query, (issue_id,))

    issue = cursor.fetchone()

    if not issue:
        print("Invalid Issue ID!")

    elif issue[1] == "Returned":
        print("This book has already been returned!")

    else:
        book_id = issue[0]

        # Update issue status and return date
        query = """
        UPDATE issued_books
        SET status = 'Returned',
            return_date = CURDATE()
        WHERE issue_id = %s
        """

        cursor.execute(query, (issue_id,))

        # Increase available book quantity
        cursor.execute(
            "UPDATE books SET quantity = quantity + 1 WHERE book_id = %s",
            (book_id,)
        )

        connection.commit()

        print("Book returned successfully!")

    cursor.close()
    connection.close()

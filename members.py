from database import create_connection


def register_member():

    name = input("Enter member name: ")
    email = input("Enter email: ")
    phone = input("Enter phone number: ")

    connection = create_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO members (name, email, phone)
    VALUES (%s, %s, %s)
    """

    values = (name, email, phone)

    cursor.execute(query, values)

    connection.commit()

    print("Member registered successfully!")

    cursor.close()
    connection.close()

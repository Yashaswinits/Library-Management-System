# Library Management System

## Project Overview

The Library Management System is a console-based application developed using **Python and MySQL**. It helps manage book records, member information, and book issuing and returning operations.

Python is used for application logic, while MySQL is used to store and manage library data. The application communicates with the database using the `mysql.connector` library.

## Technologies Used

- **Programming Language:** Python
- **Database:** MySQL
- **Database Connectivity:** MySQL Connector
- **IDE:** Visual Studio Code

## Features

The application provides the following functionalities:

1. **Add Book** – Add new books with title, author, and quantity.
2. **View Books** – Display all available book records.
3. **Search Book** – Search for books using their details.
4. **Update Book** – Modify existing book information.
5. **Delete Book** – Remove book records from the database.
6. **Register Member** – Add new library members.
7. **Issue Book** – Issue books to registered members and update available quantity.
8. **Return Book** – Record book returns and update available quantity.

## Database Structure

The project uses a MySQL database named `library_db` with three tables:

| Table | Description |
|---|---|
| `books` | Stores book details |
| `members` | Stores library member information |
| `issued_books` | Maintains book issuing and returning records |

### Table Relationships

- `books` uses `book_id` as its primary key.
- `members` uses `member_id` as its primary key.
- `issued_books` maintains references to books and members through foreign keys.

## Project Structure

```text
Library-Management-System/
│
├── main.py
├── database.py
├── books.py
├── members.py
└── transactions.py
```

- **main.py:** Displays the menu and handles user choices.
- **database.py:** Establishes the connection to the MySQL database.
- **books.py:** Handles book-related operations.
- **members.py:** Handles member registration.
- **transactions.py:** Handles book issuing and returning operations.

## Installation and Setup

### 1. Install Python

Install Python on your system.

### 2. Install MySQL

Install MySQL Server and create a database:

```sql
CREATE DATABASE library_db;
```

Create the required tables (`books`, `members`, and `issued_books`) with the columns and relationships used by the application.

### 3. Install MySQL Connector

Open your terminal and execute:

```bash
pip install mysql-connector-python
```

### 4. Configure Database Connection

Open `database.py` and configure your MySQL credentials:

```python
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_MYSQL_PASSWORD",
    database="library_db"
)
```

Replace the placeholder with your local MySQL password. Do not upload your actual database password to GitHub.

### 5. Run the Application

Navigate to the project directory and execute:

```bash
python main.py
```

The application will display a menu through which users can perform library management operations.

## Concepts Practised

- Python functions and conditional statements
- Loops and user input handling
- SQL queries
- CRUD operations
- Python and MySQL connectivity
- Primary keys and foreign keys
- Database transactions using `commit()`
- Book availability management

## Learning Outcomes

Through this project, I gained practical experience in Python programming, MySQL database management, SQL queries, database connectivity, and developing a menu-driven application.

## Future Improvements

- Add a graphical user interface.
- Implement user authentication.
- Generate reports for issued and returned books.

---

**Developed using Python and MySQL.**

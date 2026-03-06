import sqlite3

DB_NAME = "todo.db"


def setup_database():
    """Создание базы данных и таблицы tasks"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Создаем таблицу с полем is_done
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            is_done INTEGER DEFAULT 0
        )
    """)

    # Добавим несколько тестовых задач
    test_tasks = [
        ("Купить молоко", 0),
        ("Сделать домашку", 0),
        ("Позвонить маме", 1),
        ("Прочитать книгу", 0)
    ]

    cursor.executemany("INSERT INTO tasks (title, is_done) VALUES (?, ?)", test_tasks)

    conn.commit()
    conn.close()
    print(f"База данных {DB_NAME} успешно создана с тестовыми задачами!")


if __name__ == "__main__":
    setup_database()
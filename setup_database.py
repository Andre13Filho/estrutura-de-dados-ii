from database import (
    RANDOM_NUMBER_COUNT,
    clear_numbers_table,
    create_numbers_table,
    generate_random_numbers,
    get_database_connection,
    insert_numbers,
)


def populate_database() -> None:
    connection = get_database_connection()

    try:
        create_numbers_table(connection)
        clear_numbers_table(connection)
        random_numbers = generate_random_numbers()
        insert_numbers(connection, random_numbers)
    finally:
        connection.close()

    print(f"Inserted {RANDOM_NUMBER_COUNT} random numbers into the database.")


if __name__ == "__main__":
    populate_database()

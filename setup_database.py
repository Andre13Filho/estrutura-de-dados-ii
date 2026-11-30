"""Alternativa ao phpMyAdmin: cria o banco ed2, a tabela numeros e a preenche."""

import random
from typing import List

from database import (
    DatabaseSettings,
    connect_to_database,
    connect_to_server,
    create_database,
    create_numbers_table,
    replace_numbers,
)


NUMBER_COUNT = 10_000
MINIMUM_VALUE = 1
MAXIMUM_VALUE = 1_000_000


def generate_random_numbers() -> List[int]:
    return [random.randint(MINIMUM_VALUE, MAXIMUM_VALUE) for _ in range(NUMBER_COUNT)]


def populate_database(settings: DatabaseSettings) -> None:
    server_connection = connect_to_server(settings)
    try:
        create_database(server_connection, settings.database)
    finally:
        server_connection.close()

    database_connection = connect_to_database(settings)
    try:
        create_numbers_table(database_connection)
        replace_numbers(database_connection, generate_random_numbers())
    finally:
        database_connection.close()


if __name__ == "__main__":
    populate_database(DatabaseSettings.from_environment())
    print(f"{NUMBER_COUNT} números inseridos na tabela numeros.")

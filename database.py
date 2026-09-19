import os
import random
from typing import List

import mysql.connector
from mysql.connector import MySQLConnection
from dotenv import load_dotenv


RANDOM_NUMBERS_TABLE_NAME = "random_numbers"
RANDOM_NUMBER_COUNT = 10000
MINIMUM_RANDOM_VALUE = 1
MAXIMUM_RANDOM_VALUE = 1000000

load_dotenv()


def get_database_connection() -> MySQLConnection:
    connection_settings = get_connection_settings()
    return mysql.connector.connect(**connection_settings)


def get_connection_settings() -> dict:
    required_settings = {
        "host": os.getenv("MYSQL_HOST"),
        "port": os.getenv("MYSQL_PORT", "3306"),
        "user": os.getenv("MYSQL_USER"),
        "password": os.getenv("MYSQL_PASSWORD"),
        "database": os.getenv("MYSQL_DATABASE"),
    }
    missing_settings = [
        setting_name.upper()
        for setting_name, setting_value in required_settings.items()
        if not setting_value
    ]

    if missing_settings:
        missing_setting_names = ", ".join(missing_settings)
        raise ValueError(f"Missing MySQL environment variables: {missing_setting_names}")

    required_settings["port"] = int(required_settings["port"])
    return required_settings


def create_numbers_table(connection: MySQLConnection) -> None:
    create_table_statement = f"""
        CREATE TABLE IF NOT EXISTS {RANDOM_NUMBERS_TABLE_NAME} (
            id INT AUTO_INCREMENT PRIMARY KEY,
            numeric_value INT NOT NULL
        )
    """

    with connection.cursor() as database_cursor:
        database_cursor.execute(create_table_statement)
    connection.commit()


def clear_numbers_table(connection: MySQLConnection) -> None:
    delete_values_statement = f"DELETE FROM {RANDOM_NUMBERS_TABLE_NAME}"

    with connection.cursor() as database_cursor:
        database_cursor.execute(delete_values_statement)
    connection.commit()


def generate_random_numbers(
    number_count: int = RANDOM_NUMBER_COUNT,
    minimum_value: int = MINIMUM_RANDOM_VALUE,
    maximum_value: int = MAXIMUM_RANDOM_VALUE,
) -> List[int]:
    return [
        random.randint(minimum_value, maximum_value)
        for _ in range(number_count)
    ]


def insert_numbers(connection: MySQLConnection, values: List[int]) -> None:
    insert_value_statement = f"INSERT INTO {RANDOM_NUMBERS_TABLE_NAME} (numeric_value) VALUES (%s)"
    value_rows = [(numeric_value,) for numeric_value in values]

    with connection.cursor() as database_cursor:
        database_cursor.executemany(insert_value_statement, value_rows)
    connection.commit()


def fetch_numbers(connection: MySQLConnection) -> List[int]:
    select_values_statement = f"SELECT numeric_value FROM {RANDOM_NUMBERS_TABLE_NAME} ORDER BY id"

    with connection.cursor() as database_cursor:
        database_cursor.execute(select_values_statement)
        number_rows = database_cursor.fetchall()

    return [number_row[0] for number_row in number_rows]

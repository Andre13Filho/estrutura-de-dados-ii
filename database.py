import os
from dataclasses import dataclass
from typing import List

import pymysql
from pymysql.connections import Connection


NUMBERS_TABLE_NAME = "numeros"


@dataclass(frozen=True)
class DatabaseSettings:
    """Os valores padrão são os do MySQL que vem com o Vertrigo."""

    host: str = "localhost"
    port: int = 3306
    user: str = "root"
    password: str = "vertrigo"
    database: str = "ed2"

    @classmethod
    def from_environment(cls) -> "DatabaseSettings":
        defaults = cls()
        return cls(
            host=os.getenv("MYSQL_HOST", defaults.host),
            port=int(os.getenv("MYSQL_PORT", defaults.port)),
            user=os.getenv("MYSQL_USER", defaults.user),
            password=os.getenv("MYSQL_PASSWORD", defaults.password),
            database=os.getenv("MYSQL_DATABASE", defaults.database),
        )


def connect_to_server(settings: DatabaseSettings) -> Connection:
    return pymysql.connect(
        host=settings.host,
        port=settings.port,
        user=settings.user,
        password=settings.password,
    )


def connect_to_database(settings: DatabaseSettings) -> Connection:
    return pymysql.connect(
        host=settings.host,
        port=settings.port,
        user=settings.user,
        password=settings.password,
        database=settings.database,
    )


def create_database(connection: Connection, database_name: str) -> None:
    if not database_name.isidentifier():
        raise ValueError(f"Nome de banco inválido: {database_name!r}")

    with connection.cursor() as cursor:
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{database_name}`")
    connection.commit()


def create_numbers_table(connection: Connection) -> None:
    with connection.cursor() as cursor:
        cursor.execute(
            f"""
            CREATE TABLE IF NOT EXISTS {NUMBERS_TABLE_NAME} (
                id INT AUTO_INCREMENT PRIMARY KEY,
                valor INT NOT NULL
            )
            """
        )
    connection.commit()


def replace_numbers(connection: Connection, values: List[int]) -> None:
    with connection.cursor() as cursor:
        cursor.execute(f"TRUNCATE TABLE {NUMBERS_TABLE_NAME}")
        cursor.executemany(
            f"INSERT INTO {NUMBERS_TABLE_NAME} (valor) VALUES (%s)",
            [(value,) for value in values],
        )
    connection.commit()


def fetch_numbers(connection: Connection) -> List[int]:
    with connection.cursor() as cursor:
        cursor.execute(f"SELECT valor FROM {NUMBERS_TABLE_NAME} ORDER BY id")
        rows = cursor.fetchall()

    return [row[0] for row in rows]

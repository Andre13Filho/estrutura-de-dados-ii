import os
from getpass import getpass
from dataclasses import dataclass
from typing import List

import pymysql
from pymysql.connections import Connection


NUMBERS_TABLE_NAME = "numeros"


DEFAULT_HOST = "localhost"
DEFAULT_PORT = 3306
DEFAULT_USER = "root"
DEFAULT_DATABASE = "ed2"


@dataclass(frozen=True)
class DatabaseSettings:
    password: str
    host: str = DEFAULT_HOST
    port: int = DEFAULT_PORT
    user: str = DEFAULT_USER
    database: str = DEFAULT_DATABASE

    @classmethod
    def from_environment(cls) -> "DatabaseSettings":
        """A senha nunca fica no código: vem de MYSQL_PASSWORD ou é pedida no terminal."""
        return cls(
            password=_read_password(),
            host=os.getenv("MYSQL_HOST", DEFAULT_HOST),
            port=int(os.getenv("MYSQL_PORT", DEFAULT_PORT)),
            user=os.getenv("MYSQL_USER", DEFAULT_USER),
            database=os.getenv("MYSQL_DATABASE", DEFAULT_DATABASE),
        )


def _read_password() -> str:
    password = os.getenv("MYSQL_PASSWORD")

    if password is None:
        password = getpass("Senha do MySQL (usuário root do Vertrigo): ")

    return password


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

from typing import List

from benchmark import benchmark_sort_methods
from database import DatabaseSettings, connect_to_database, fetch_numbers
from report import format_report
from sorting import SORT_METHODS


def load_numbers(settings: DatabaseSettings) -> List[int]:
    connection = connect_to_database(settings)
    try:
        numbers = fetch_numbers(connection)
    finally:
        connection.close()

    if not numbers:
        raise ValueError("A tabela numeros está vazia. Rode setup_database.py ou preencha pelo phpMyAdmin.")

    return numbers


def main() -> None:
    numbers = load_numbers(DatabaseSettings.from_environment())
    results = benchmark_sort_methods(SORT_METHODS, numbers)
    print(format_report(results, len(numbers)))


if __name__ == "__main__":
    main()

from typing import List

from benchmark import BenchmarkResult


PREVIEW_SIZE = 5
NAME_WIDTH = 15
PREVIEW_WIDTH = 72
STATUS_WIDTH = 6
TIME_WIDTH = 12
TABLE_WIDTH = NAME_WIDTH + PREVIEW_WIDTH + STATUS_WIDTH + TIME_WIDTH + 3


def format_report(results: List[BenchmarkResult], value_count: int) -> str:
    lines = [
        f"Comparação de métodos de ordenação ({value_count} números do MySQL)",
        "=" * TABLE_WIDTH,
        _format_row("Método", "Resultado", "Status", "Tempo (ms)"),
        "-" * TABLE_WIDTH,
    ]
    lines.extend(_format_result(result) for result in results)
    lines.append("=" * TABLE_WIDTH)
    return "\n".join(lines)


def _format_result(result: BenchmarkResult) -> str:
    return _format_row(
        result.method_name,
        format_preview(result.sorted_values),
        "OK" if result.is_correct else "ERRO",
        f"{result.elapsed_milliseconds:.3f}",
    )


def _format_row(name: str, preview: str, status: str, time: str) -> str:
    return (
        f"{name:<{NAME_WIDTH}} {preview:<{PREVIEW_WIDTH}} "
        f"{status:<{STATUS_WIDTH}} {time:>{TIME_WIDTH}}"
    )


def format_preview(values: List[int]) -> str:
    if len(values) <= 2 * PREVIEW_SIZE:
        return ", ".join(map(str, values))

    first_values = ", ".join(map(str, values[:PREVIEW_SIZE]))
    last_values = ", ".join(map(str, values[-PREVIEW_SIZE:]))
    return f"{first_values} ... {last_values}"

from csv import DictReader
from typing import Any, Dict, Iterable, List

from tabulate import tabulate
from .reports import FilterRule, Report


def parse_into_num(str_num: str) -> int | float:
    """Parses string into floa or int."""
    prsd = float(str_num)

    return int(prsd) if prsd.is_integer() else prsd


def parse_cell(value: str) -> int | float | str:
    try:
        return parse_into_num(value)
    except ValueError:
        return value


def filter_dict(
    dct: dict[str, str],
    filter_rules: list[FilterRule],
) -> list[Any] | None:
    values: list[Any] = []

    for key, predicate in filter_rules:
        if key not in dct:
            return None

        value = parse_cell(dct[key])

        if not predicate(value):
            return None

        values.append(value)

    return values


def load_csv(paths: Iterable[str]) -> tuple[Dict[str | Any, str | Any], ...]:
    """Loads csv tables into the memory. Jhonny Mnemonic would die out of jelousy."""
    ans: List[Dict[str | Any, str | Any]] = []

    for path in paths:
        with open(path, mode="r", encoding="utf-8") as f:
            reader = DictReader(f)

            for line in reader:
                ans.append(line)

    return tuple(ans)


def parse_data(
    csv_data: tuple[Dict[str | Any, str | Any], ...], report: Report
) -> List[List[Any]]:
    """
    Validates report filter rules, filters and sorts loaded csv data, and returns a list suited for tabulate to print.
    """
    if not csv_data:
        return []

    table_headers = list(csv_data[0].keys())
    report.validate_rules(table_headers)

    tabulate_headers: List[str] = report.all_filter_cols()
    tabulate_rows: List[List[Any]] = []

    for line in csv_data:
        filtered_data = filter_dict(line, report.filter_rules)

        if filtered_data is not None:
            tabulate_rows.append(filtered_data)

    if report.sort_by:
        tabulate_rows.sort(
            key=lambda row: row[tabulate_headers.index(report.sort_by)],  # type: ignore
            reverse=report.reverse,
        )

    return [tabulate_headers, *tabulate_rows]


def print_table(data: List[Any]) -> None:
    """Prints the data."""
    print(tabulate(data, headers="firstrow", tablefmt="grid"))

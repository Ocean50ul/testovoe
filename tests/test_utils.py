from pathlib import Path
import pytest
from metrics_handler.utils import (
    parse_into_num,
    parse_cell,
    filter_dict,
    load_csv,
    parse_data,
)
from metrics_handler.reports import FilterRule, Report


def test_parse_into_num_int():
    int_str = "40"
    prsd = parse_into_num(int_str)

    assert prsd == 40


def test_parse_into_num_float():
    float_str = "40.0"
    prsd = parse_into_num(float_str)

    assert prsd == 40.0


def test_parse_into_num_invalid_string():
    not_a_num = "invalid"
    with pytest.raises(ValueError):
        parse_into_num(not_a_num)


def test_parse_cell_converts_number():
    assert parse_cell("15") == 15


def test_parse_cell_keeps_string():
    assert parse_cell("hello") == "hello"


def test_filter_dict_all_rules_pass():
    row = {
        "title": "Some video",
        "ctr": "20",
        "retention_rate": "35",
    }

    rules = [
        FilterRule("title", lambda x: True),  # type: ignore
        FilterRule("ctr", lambda x: x > 15),  # type: ignore
        FilterRule("retention_rate", lambda x: x < 40),  # type: ignore
    ]

    assert filter_dict(row, rules) == ["Some video", 20, 35]


def test_filter_dict_filter_fails():
    row = {
        "title": "Some video",
        "ctr": "10",
    }

    rules = [
        FilterRule("ctr", lambda x: x > 15),  # type: ignore
    ]

    assert filter_dict(row, rules) is None


def test_filter_dict_key_missing():
    row = {
        "title": "Some video",
    }

    rules = [
        FilterRule("ctr", lambda x: x > 15),  # type: ignore
    ]

    assert filter_dict(row, rules) is None


def test_load_csv_single_file(tmp_path: Path):
    csv_file = tmp_path / "data.csv"
    csv_file.write_text("title,ctr\nVideo A,20\nVideo B,10\n", encoding="utf-8")

    result = load_csv([str(csv_file)])

    assert result == (
        {"title": "Video A", "ctr": "20"},
        {"title": "Video B", "ctr": "10"},
    )


def test_load_csv_multiple_files(tmp_path: Path):
    first = tmp_path / "first.csv"
    second = tmp_path / "second.csv"

    first.write_text("title,ctr\nVideo A,20\n", encoding="utf-8")
    second.write_text("title,ctr\nVideo B,10\n", encoding="utf-8")

    result = load_csv([str(first), str(second)])

    assert result == (
        {"title": "Video A", "ctr": "20"},
        {"title": "Video B", "ctr": "10"},
    )


def test_parse_data_filters_matching_rows():
    csv_data = (
        {"title": "Video A", "ctr": "20", "retention_rate": "35"},
        {"title": "Video B", "ctr": "10", "retention_rate": "50"},
    )

    report = (
        Report("clickbait")
        .add_filter_rule("title")
        .add_filter_rule("ctr", lambda x: x > 15)  # type: ignore
        .add_filter_rule("retention_rate", lambda x: x < 40)  # type: ignore
    )

    result = parse_data(csv_data, report)

    assert result == [
        ["title", "ctr", "retention_rate"],
        ["Video A", 20, 35],
    ]


def test_parse_data_sorts_rows():
    csv_data = (
        {"title": "Video A", "ctr": "20"},
        {"title": "Video B", "ctr": "30"},
        {"title": "Video C", "ctr": "10"},
    )

    report = (
        Report("clickbait")
        .add_filter_rule("title")
        .add_filter_rule("ctr")
        .set_sort_by("ctr", reverse=True)
    )

    result = parse_data(csv_data, report)

    assert result == [
        ["title", "ctr"],
        ["Video B", 30],
        ["Video A", 20],
        ["Video C", 10],
    ]


def test_parse_data_returns_empty_list_for_empty_data():
    assert parse_data((), Report("empty")) == []

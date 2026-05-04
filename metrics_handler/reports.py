from collections.abc import Callable
from typing import NamedTuple
import logging


Value = int | float | str


class FilterRule(NamedTuple):
    col_name: str
    predicate: Callable[[Value], bool]


class Report:
    def __init__(self, name: str) -> None:
        self.name = name
        self.filter_rules: list[FilterRule] = []
        self.sort_by: str | None = None
        self.reverse = False

    def add_filter_rule(
        self,
        col_name: str,
        predicate: Callable[[Value], bool] | None = None,
    ) -> "Report":
        if predicate is None:
            predicate = lambda _: True

        self.filter_rules.append(FilterRule(col_name, predicate))
        return self

    def set_sort_by(self, col_name: str, reverse: bool = False) -> "Report":
        self.sort_by = col_name
        self.reverse = reverse
        return self

    def all_filter_cols(self) -> list[str]:
        return [rule.col_name for rule in self.filter_rules]

    def validate_rules(self, table_headers: list[str]) -> "Report":
        valid_rules: list[FilterRule] = []

        for rule in self.filter_rules:
            if rule.col_name in table_headers:
                valid_rules.append(rule)
            else:
                logging.error(
                    f"WARNING! WRONG COLUMN NAME FOR FILTER RULE <{self.name}>: column <{rule.col_name}> doesn't exist."
                )

        self.filter_rules = valid_rules

        if self.sort_by is not None and self.sort_by not in table_headers:
            logging.error(
                f"Failed to set up sorting column: column <{self.sort_by}> doesn't exist."
            )
            self.sort_by = None

        return self


IMPLEMENTED_REPORTS: dict[str, Report] = {
    "clickbait": Report("clickbait")
    .add_filter_rule("title")
    .add_filter_rule("ctr", lambda x: x > 15)  # type: ignore
    .add_filter_rule("retention_rate", lambda x: x < 40)  # type: ignore
    .set_sort_by("ctr", reverse=True)
}

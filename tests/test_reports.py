from metrics_handler.reports import Report


def test_add_filter_rule():
    report = Report("clickbait").add_filter_rule("ctr", lambda x: x > 15)  # type: ignore

    assert report.filter_rules[0].col_name == "ctr"
    assert report.filter_rules[0].predicate(20) is True
    assert report.filter_rules[0].predicate(10) is False


def test_add_filter_rule_without_predicate():
    report = Report("clickbait").add_filter_rule("title")

    rule = report.filter_rules[0]

    assert rule.col_name == "title"
    assert rule.predicate("anything") is True
    assert rule.predicate(123) is True


def test_set_sort_by():
    report = Report("clickbait").set_sort_by("ctr", reverse=True)

    assert report.sort_by == "ctr"
    assert report.reverse is True


def test_validate_rules():
    report = (
        Report("clickbait")
        .add_filter_rule("title")
        .add_filter_rule("missing_column")
        .add_filter_rule("ctr")
    )

    report.validate_rules(["title", "ctr"])

    assert report.all_filter_cols() == ["title", "ctr"]


def test_validate_rules_invalid_sort():
    report = Report("clickbait").set_sort_by("missing_column")

    report.validate_rules(["title", "ctr"])

    assert report.sort_by is None

## Usage

```bash
uv sync
uv run python main.py -f <file_paths> -r <report_type>
uv run pytest
```

Only "clickbait" report type is implemented.

To add new report type:
- go to metrics_handler/reports.py
- add new Report instance to the IMPLEMENTED_REPORTS dict
- add filter rules via Report.add_filter_rule(column_name, filter_function)
- add sorting rule via Report.set_sort_by(column_name, reverse=True/False)

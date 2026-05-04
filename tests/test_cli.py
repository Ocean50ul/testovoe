import pytest
from os.path import exists as path_exists
from argparse import ArgumentTypeError
from pathlib import Path

from metrics_handler.cli import validate_path


def test_path_validation_invalid_path():
    invalid_path = "./should/not/exist/g1bb3r15h.2x2"

    assert not path_exists(invalid_path)

    with pytest.raises(ArgumentTypeError):
        validate_path(invalid_path)


def test_path_validation_valid_path(tmp_path: Path):
    test_file = tmp_path / "test_file.txt"
    test_file.write_text("test file text")

    test_file_path = str(test_file)
    validated_path = validate_path(test_file_path)

    assert validated_path == test_file_path

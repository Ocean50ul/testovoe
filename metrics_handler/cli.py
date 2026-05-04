import os
from dataclasses import dataclass
from collections.abc import Callable
from typing import Any, List
from argparse import ArgumentParser, Namespace, ArgumentTypeError

from .reports import IMPLEMENTED_REPORTS


@dataclass(frozen=True)
class ArgparserArgument:
    """Dataclass that represents a cli argument for argparser builder."""

    flags: List[str]
    dest: str
    type_validator: Callable[[str], Any] | None = None
    choices: tuple[str, ...] | None = None
    nargs: str | None = None
    required: bool = False
    help: str = ">>> HELP STRING WAS NOT IMPLEMENTED FOR THIS ARG <<<"


def validate_path(path: str) -> str:
    """Function that validates path passed to --file/-f exists.

    RAISES: ArgumentTypeError if path doesn't exist.
    """
    if not os.path.exists(path):
        raise ArgumentTypeError(f"file <{path}> not found.")

    return path


DEFINED_ARGUMENTS: tuple[ArgparserArgument, ...] = (
    ArgparserArgument(
        flags=["-f", "--file"],
        type_validator=validate_path,
        dest="input_files",
        nargs="+",
        required=True,
        help="THIS IS HELP FOR -f",
    ),
    ArgparserArgument(
        flags=["-r", "--report"],
        dest="report_type",
        required=True,
        choices=tuple(IMPLEMENTED_REPORTS.keys()),
        help="THIS IS HELP FOR -r",
    ),
)


@dataclass(frozen=True)
class ParsedArgs:
    """Class that represent parsed and thus valid arguments."""

    input_files: tuple[str, ...]
    report_type: str

    @classmethod
    def from_namespace(cls, namespace: Namespace) -> "ParsedArgs":
        return ParsedArgs(
            input_files=namespace.input_files,
            report_type=namespace.report_type,
        )


def init_parser() -> ArgumentParser:
    """Function that builds ArgumentParser class."""
    parser = ArgumentParser()

    for argument in DEFINED_ARGUMENTS:
        parser.add_argument(
            *argument.flags,
            dest=argument.dest,
            help=argument.help,
            required=argument.required,
            nargs=argument.nargs,
            type=argument.type_validator,  # type: ignore
            choices=argument.choices,
        )

    return parser


def parse_args(parser: ArgumentParser) -> ParsedArgs:
    """Function that parses arguments and returns ParsedArgs."""
    args = parser.parse_args()

    return ParsedArgs.from_namespace(args)

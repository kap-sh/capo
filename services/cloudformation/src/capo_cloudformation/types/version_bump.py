"""Generated from Smithy shape ``com.amazonaws.cloudformation#VersionBump``."""

from typing import Literal, TypeAlias

VersionBump: TypeAlias = Literal[
    "MAJOR",
    "MINOR",
]


# --- awsQuery ser/de ---
def to_query_text(value: VersionBump) -> str:
    return value


def serialize_query(
    value: VersionBump, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))

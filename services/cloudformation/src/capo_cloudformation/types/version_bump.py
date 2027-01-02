"""Generated from Smithy shape ``com.amazonaws.cloudformation#VersionBump``."""

from typing import Literal, TypeAlias

VersionBump: TypeAlias = Literal[
    "MAJOR",
    "MINOR",
]


# --- awsQuery ser/de ---
def _to_query_text(value: VersionBump) -> str:
    return value


def _serialize_query(
    value: VersionBump, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))

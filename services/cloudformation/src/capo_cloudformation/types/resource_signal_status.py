"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourceSignalStatus``."""

from typing import Literal, TypeAlias

ResourceSignalStatus: TypeAlias = Literal[
    "SUCCESS",
    "FAILURE",
]


# --- awsQuery ser/de ---
def to_query_text(value: ResourceSignalStatus) -> str:
    return value


def serialize_query(
    value: ResourceSignalStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))

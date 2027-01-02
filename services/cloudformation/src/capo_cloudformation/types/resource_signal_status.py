"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourceSignalStatus``."""

from typing import Literal, TypeAlias

ResourceSignalStatus: TypeAlias = Literal[
    "SUCCESS",
    "FAILURE",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ResourceSignalStatus) -> str:
    return value


def _serialize_query(
    value: ResourceSignalStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))

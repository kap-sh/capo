"""Generated from Smithy shape ``com.amazonaws.cloudformation#ChangeSetType``."""

from typing import Literal, TypeAlias

ChangeSetType: TypeAlias = Literal[
    "CREATE",
    "UPDATE",
    "IMPORT",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ChangeSetType) -> str:
    return value


def _serialize_query(
    value: ChangeSetType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))

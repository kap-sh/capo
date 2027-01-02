"""Generated from Smithy shape ``com.amazonaws.iam#assignmentStatusType``."""

from typing import Literal, TypeAlias

assignmentStatusType: TypeAlias = Literal[
    "Assigned",
    "Unassigned",
    "Any",
]


# --- awsQuery ser/de ---
def _to_query_text(value: assignmentStatusType) -> str:
    return value


def _serialize_query(
    value: assignmentStatusType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))

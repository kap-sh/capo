"""Generated from Smithy shape ``com.amazonaws.rds#CustomEngineVersionStatus``."""

from typing import Literal, TypeAlias

CustomEngineVersionStatus: TypeAlias = Literal[
    "available",
    "inactive",
    "inactive-except-restore",
]


# --- awsQuery ser/de ---
def to_query_text(value: CustomEngineVersionStatus) -> str:
    return value


def serialize_query(
    value: CustomEngineVersionStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))

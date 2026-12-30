"""Generated from Smithy shape ``com.amazonaws.redshift#ScheduledActionTypeValues``."""

from typing import Literal, TypeAlias

ScheduledActionTypeValues: TypeAlias = Literal[
    "ResizeCluster",
    "PauseCluster",
    "ResumeCluster",
]


# --- awsQuery ser/de ---
def to_query_text(value: ScheduledActionTypeValues) -> str:
    return value


def serialize_query(
    value: ScheduledActionTypeValues, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))

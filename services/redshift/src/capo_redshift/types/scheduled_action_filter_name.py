"""Generated from Smithy shape ``com.amazonaws.redshift#ScheduledActionFilterName``."""

from typing import Literal, TypeAlias

ScheduledActionFilterName: TypeAlias = Literal[
    "cluster-identifier",
    "iam-role",
]


# --- awsQuery ser/de ---
def to_query_text(value: ScheduledActionFilterName) -> str:
    return value


def serialize_query(
    value: ScheduledActionFilterName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))

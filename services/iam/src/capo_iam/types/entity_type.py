"""Generated from Smithy shape ``com.amazonaws.iam#EntityType``."""

from typing import Literal, TypeAlias

EntityType: TypeAlias = Literal[
    "User",
    "Role",
    "Group",
    "LocalManagedPolicy",
    "AWSManagedPolicy",
]


# --- awsQuery ser/de ---
def to_query_text(value: EntityType) -> str:
    return value


def serialize_query(
    value: EntityType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))

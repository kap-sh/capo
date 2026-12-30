"""Generated from Smithy shape ``com.amazonaws.iam#AttachmentType``."""

from typing import Literal, TypeAlias

AttachmentType: TypeAlias = Literal[
    "user",
    "group",
    "role",
]


# --- awsQuery ser/de ---
def to_query_text(value: AttachmentType) -> str:
    return value


def serialize_query(
    value: AttachmentType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))

"""Generated from Smithy shape ``com.amazonaws.ec2#CopyTagsFromSource``."""

from typing import Literal, TypeAlias

CopyTagsFromSource: TypeAlias = Literal["volume",]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: CopyTagsFromSource) -> str:
    return value


def serialize_ec2_query(
    value: CopyTagsFromSource, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))

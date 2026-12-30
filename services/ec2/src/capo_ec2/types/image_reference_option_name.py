"""Generated from Smithy shape ``com.amazonaws.ec2#ImageReferenceOptionName``."""

from typing import Literal, TypeAlias

ImageReferenceOptionName: TypeAlias = Literal[
    "state-name",
    "version-depth",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: ImageReferenceOptionName) -> str:
    return value


def serialize_ec2_query(
    value: ImageReferenceOptionName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))

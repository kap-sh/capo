"""Generated from Smithy shape ``com.amazonaws.ec2#DefaultInstanceMetadataTagsState``."""

from typing import Literal, TypeAlias

DefaultInstanceMetadataTagsState: TypeAlias = Literal[
    "disabled",
    "enabled",
    "no-preference",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: DefaultInstanceMetadataTagsState) -> str:
    return value


def serialize_ec2_query(
    value: DefaultInstanceMetadataTagsState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))

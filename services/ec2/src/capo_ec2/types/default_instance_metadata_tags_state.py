"""Generated from Smithy shape ``com.amazonaws.ec2#DefaultInstanceMetadataTagsState``."""

from typing import Literal, TypeAlias

DefaultInstanceMetadataTagsState: TypeAlias = Literal[
    "disabled",
    "enabled",
    "no-preference",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: DefaultInstanceMetadataTagsState) -> str:
    return value


def _serialize_ec2_query(
    value: DefaultInstanceMetadataTagsState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))

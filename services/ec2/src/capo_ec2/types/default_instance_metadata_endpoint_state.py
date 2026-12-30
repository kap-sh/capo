"""Generated from Smithy shape ``com.amazonaws.ec2#DefaultInstanceMetadataEndpointState``."""

from typing import Literal, TypeAlias

DefaultInstanceMetadataEndpointState: TypeAlias = Literal[
    "disabled",
    "enabled",
    "no-preference",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: DefaultInstanceMetadataEndpointState) -> str:
    return value


def serialize_ec2_query(
    value: DefaultInstanceMetadataEndpointState,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))

"""Generated from Smithy shape ``com.amazonaws.ec2#FleetInstanceMetadataEndpointState``."""

from typing import Literal, TypeAlias

FleetInstanceMetadataEndpointState: TypeAlias = Literal[
    "disabled",
    "enabled",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: FleetInstanceMetadataEndpointState) -> str:
    return value


def serialize_ec2_query(
    value: FleetInstanceMetadataEndpointState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))

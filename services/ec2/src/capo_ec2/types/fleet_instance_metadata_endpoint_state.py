"""Generated from Smithy shape ``com.amazonaws.ec2#FleetInstanceMetadataEndpointState``."""

from typing import Literal, TypeAlias

FleetInstanceMetadataEndpointState: TypeAlias = Literal[
    "disabled",
    "enabled",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: FleetInstanceMetadataEndpointState) -> str:
    return value


def _serialize_ec2_query(
    value: FleetInstanceMetadataEndpointState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))

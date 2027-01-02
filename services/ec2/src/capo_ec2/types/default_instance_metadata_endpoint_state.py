"""Generated from Smithy shape ``com.amazonaws.ec2#DefaultInstanceMetadataEndpointState``."""

from typing import Literal, TypeAlias

DefaultInstanceMetadataEndpointState: TypeAlias = Literal[
    "disabled",
    "enabled",
    "no-preference",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: DefaultInstanceMetadataEndpointState) -> str:
    return value


def _serialize_ec2_query(
    value: DefaultInstanceMetadataEndpointState,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))

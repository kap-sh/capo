"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyAvailabilityZoneOptInStatus``."""

from typing import Literal, TypeAlias

ModifyAvailabilityZoneOptInStatus: TypeAlias = Literal[
    "opted-in",
    "not-opted-in",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: ModifyAvailabilityZoneOptInStatus) -> str:
    return value


def serialize_ec2_query(
    value: ModifyAvailabilityZoneOptInStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))

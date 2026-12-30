"""Generated from Smithy shape ``com.amazonaws.ec2#SnapshotAttributeName``."""

from typing import Literal, TypeAlias

SnapshotAttributeName: TypeAlias = Literal[
    "productCodes",
    "createVolumePermission",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: SnapshotAttributeName) -> str:
    return value


def serialize_ec2_query(
    value: SnapshotAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))

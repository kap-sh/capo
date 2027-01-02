"""Generated from Smithy shape ``com.amazonaws.ec2#SnapshotAttributeName``."""

from typing import Literal, TypeAlias

SnapshotAttributeName: TypeAlias = Literal[
    "productCodes",
    "createVolumePermission",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: SnapshotAttributeName) -> str:
    return value


def _serialize_ec2_query(
    value: SnapshotAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))

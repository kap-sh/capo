"""Generated from Smithy shape ``com.amazonaws.ec2#VolumeAttributeName``."""

from typing import Literal, TypeAlias

VolumeAttributeName: TypeAlias = Literal[
    "autoEnableIO",
    "productCodes",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: VolumeAttributeName) -> str:
    return value


def _serialize_ec2_query(
    value: VolumeAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))

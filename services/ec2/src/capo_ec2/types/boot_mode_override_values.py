"""Generated from Smithy shape ``com.amazonaws.ec2#BootModeOverrideValues``."""

from typing import Literal, TypeAlias

BootModeOverrideValues: TypeAlias = Literal["uefi",]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: BootModeOverrideValues) -> str:
    return value


def serialize_ec2_query(
    value: BootModeOverrideValues, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))

"""Generated from Smithy shape ``com.amazonaws.ec2#ResetFpgaImageAttributeName``."""

from typing import Literal, TypeAlias

ResetFpgaImageAttributeName: TypeAlias = Literal["loadPermission",]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: ResetFpgaImageAttributeName) -> str:
    return value


def serialize_ec2_query(
    value: ResetFpgaImageAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
